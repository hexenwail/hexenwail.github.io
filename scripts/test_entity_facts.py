#!/usr/bin/env python3
"""Tests for entity-facts.py on a synthetic pak and game-code tree.

Run: python3 scripts/test_entity_facts.py   (needs PyYAML)
"""
import importlib.util
import io
import os
import struct
import tempfile
import unittest
from contextlib import redirect_stdout

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("entity_facts", os.path.join(HERE, "entity-facts.py"))
ef = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ef)


def make_bsp(entities: str) -> bytes:
    """A BSP29 header with only lump 0 (entities) filled in."""
    ents = entities.encode("latin1")
    header_len = 4 + 15 * 8
    header = struct.pack("<i", 29) + struct.pack("<ii", header_len, len(ents)) + b"\0" * 14 * 8
    return header + ents


def make_pak(path: str, files: dict) -> None:
    body, dirents, ofs = b"", b"", 12
    for name, data in files.items():
        dirents += struct.pack("<56sii", name.encode(), ofs + len(body), len(data))
        body += data
    with open(path, "wb") as f:
        f.write(struct.pack("<4sii", b"PACK", 12 + len(body), len(dirents)) + body + dirents)


DOOR = '/*QUAKED func_door (0 .5 .8) ? START_OPEN x DONT_LINK\nA door.\n*/\n'
TRAIN = '/*QUAKED func_train_mp (0 .5 .8) ? invisible\nA train.\n*/\n'


class EntityFacts(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = self.tmp.name
        for sub, text in (("h2", DOOR), ("portals", DOOR + TRAIN), ("hw", "")):
            os.makedirs(os.path.join(d, "hc", sub))
            with open(os.path.join(d, "hc", sub, "a.hc"), "w") as f:
                f.write(text)
        ents = lambda n: "".join('{\n"classname" "func_door"\n}\n' for _ in range(n))
        self.pak = os.path.join(d, "pak0.pak")
        make_pak(self.pak, {"maps/a.bsp": make_bsp(ents(3)), "maps/b.bsp": make_bsp(ents(5)),
                            "maps/c.bsp": make_bsp(ents(1)), "maps/d.bsp": make_bsp(ents(1)),
                            "gfx/x.lmp": b"junk"})
        self.directory = os.path.join(d, "entities")
        os.mkdir(self.directory)
        self.data = os.path.join(self.directory, "func_door.yaml")

    def tearDown(self):
        self.tmp.cleanup()

    def run_tool(self, records, *extra):
        for rec in records:
            with open(os.path.join(self.directory, rec["name"] + ".yaml"), "w") as f:
                f.write("# header\n")
                yaml.safe_dump(rec, f)
        out = io.StringIO()
        with redirect_stdout(out):
            rc = ef.main(["--hc", os.path.join(self.tmp.name, "hc"), "--pak", self.pak,
                          "--data", self.directory, *extra])
        return rc, out.getvalue()

    def test_counts_per_map(self):
        c = ef.read_counts([self.pak])
        self.assertEqual(dict(c["func_door"]), {"a.bsp": 3, "b.bsp": 5, "c.bsp": 1, "d.bsp": 1})

    def test_quaked_games_and_flags_skip_x(self):
        q = ef.read_quaked(os.path.join(self.tmp.name, "hc"))
        self.assertEqual(q["func_door"]["games"], ["Hexen II", "Portal of Praevus"])
        self.assertEqual(q["func_train_mp"]["games"], ["Portal of Praevus"])
        want = ef.derive("func_door", q["func_door"], ef.read_counts([self.pak]), [])
        self.assertEqual([(f["value"], f["name"]) for f in want["spawnflags"]],
                         [("1", "START_OPEN"), ("4", "DONT_LINK")])
        # Include even the fourth map; ties are ordered by filename.
        self.assertEqual([(r["map"], r["count"]) for r in want["ravenMaps"]],
                         [("b.bsp", 5), ("a.bsp", 3), ("c.bsp", 1), ("d.bsp", 1)])

    def test_vanilla_requires_compact_declarations_but_not_expansion_exclusives(self):
        with open(os.path.join(self.tmp.name, "hc", "h2", "a.hc"), "a") as f:
            f.write("/*QUAKED obj_bonepile(0 .1 .6) (-10 -10 0) (10 10 10)\nBones.\n*/\n")
        rc, out = self.run_tool([{"name": "func_door"}], "--vanilla", "--write")
        self.assertEqual(rc, 1)
        self.assertIn("obj_bonepile: missing Hexen II reference page", out)
        rc, out = self.run_tool([{"name": "obj_bonepile"}], "--vanilla", "--write")
        self.assertEqual(rc, 0, out)

    def test_variant_bits_keep_their_games_and_distinct_descriptions(self):
        # Shared bit, renamed bit, and the same editor label on two bits.
        for sub in ("portals", "hw"):
            with open(os.path.join(self.tmp.name, "hc", sub, "a.hc"), "w") as f:
                f.write(DOOR.replace("x DONT_LINK", "x inactive inactive"))
        rec = {"name": "func_door", "spawnflags": [
            {"bit": "2", "name": "inactive", "desc": "switch"},
            {"bit": "3", "name": "inactive", "desc": "generic"}]}
        self.assertEqual(self.run_tool([rec], "--write")[0], 0)
        with open(self.data) as f:
            written = yaml.safe_load(f)
        variants = ["Portal of Praevus", "HexenWorld"]
        flags = written["spawnflags"]
        self.assertEqual([(f["value"], f["name"], f.get("games"), f["desc"]) for f in flags], [
            ("1", "START_OPEN", None, ""),
            ("4", "DONT_LINK", ["Hexen II"], ""),
            ("4", "inactive", variants, "switch"),
            ("8", "inactive", variants, "generic")])
        self.assertEqual(self.run_tool([written])[0], 0)
        del flags[2]["games"]
        rc, out = self.run_tool([written])
        self.assertEqual(rc, 1)
        self.assertIn("spawnflags", out)

    def test_wrong_flag_value_is_reported(self):
        rec = {"name": "func_door", "games": ["Hexen II", "Portal of Praevus"],
               "spawnflags": [{"value": "1", "name": "START_OPEN"}, {"value": "32", "name": "DONT_LINK"}],
               "ravenMaps": [{"map": m + ".bsp", "count": n}
                             for m, n in (("b", 5), ("a", 3), ("c", 1), ("d", 1))]}
        rc, out = self.run_tool([rec])
        self.assertEqual(rc, 1)
        self.assertIn("spawnflags", out)

    def test_unknown_entity_is_reported(self):
        rc, out = self.run_tool([{"name": "trigger_secret"}])
        self.assertEqual(rc, 1)
        self.assertIn("trigger_secret: no QUAKED definition", out)

    def test_bad_filename_does_not_silently_replace_a_page(self):
        with open(self.data, "w") as f:
            f.write("name: func_train_mp\n")
        rc, out = self.run_tool([], "--write")
        self.assertEqual(rc, 1)
        self.assertIn("func_door.yaml", out)
        with open(self.data) as f:
            self.assertEqual(f.read(), "name: func_train_mp\n")

    def test_gamecode_only_refresh_preserves_map_counts_across_files(self):
        self.run_tool([{"name": "func_door"}, {"name": "func_train_mp"}], "--write")
        with open(self.data) as f:
            rec = yaml.safe_load(f)
        rec["games"] = ["Hexen II"]
        with open(self.data, "w") as f:
            yaml.safe_dump(rec, f)
        with redirect_stdout(io.StringIO()):
            rc = ef.main(["--hc", os.path.join(self.tmp.name, "hc"), "--data", self.directory, "--write"])
        self.assertEqual(rc, 0)
        with open(self.data) as f:
            written = yaml.safe_load(f)
        self.assertEqual(written["games"], ["Hexen II", "Portal of Praevus"])
        self.assertEqual(written["ravenMaps"][-1], {"map": "d.bsp", "count": 1})
        with open(os.path.join(self.directory, "func_train_mp.yaml")) as f:
            self.assertEqual(yaml.safe_load(f)["games"], ["Portal of Praevus"])

    def test_write_then_check_is_clean_and_keeps_desc(self):
        rec = {"name": "func_door", "summary": "s", "body": "line one\nline two\n",
               "spawnflags": [{"value": "9", "name": "START_OPEN", "desc": "keep me"}]}
        rc, _ = self.run_tool([rec], "--write")
        self.assertEqual(rc, 0)
        with open(self.data) as f:
            text = f.read()
        self.assertTrue(text.startswith("# header\n"))
        self.assertIn("body: |", text)
        written = yaml.safe_load(text)
        self.assertEqual(written["spawnflags"][0]["desc"], "keep me")
        self.assertEqual(written["spawnflags"][1]["desc"], "")
        out = io.StringIO()
        with redirect_stdout(out):
            rc = ef.main(["--hc", os.path.join(self.tmp.name, "hc"), "--pak", self.pak, "--data", self.directory])
        self.assertEqual(rc, 0, out.getvalue())


if __name__ == "__main__":
    unittest.main()
