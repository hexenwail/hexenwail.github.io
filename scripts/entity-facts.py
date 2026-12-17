#!/usr/bin/env python3
"""Check (or rewrite) the facts in data/entities.yaml against their sources.

Three fields of every record are not opinion, and this script derives them:

  games       which game code defines the entity: Hexen II (hc/h2), Portal of
              Praevus (hc/portals), HexenWorld (hc/hw), from the /*QUAKED*/
              definitions the level editors read.
  spawnflags  name and value by bit across the QUAKED lines ("x" skipped).
              Only flags that vary list their games. Keep the author's prose
              separate for different bits with the same label.
  ravenMaps   the three Raven maps that use the entity most, counted from the
              entity lumps of the retail BSPs inside the given .pak files.

Neither the game code nor the retail data is in this repository (the data is
not ours to redistribute), so the script takes their paths and is run by hand:

  python3 scripts/entity-facts.py --hc ../hexenwail/gamecode/hc \\
      --pak ~/hexen2/data1/pak0.pak --pak ~/hexen2/data1/pak1.pak \\
      --pak ~/hexen2/portals/pak3.pak            # report mismatches, exit 1 if any
  ... --write                                    # rewrite those three fields

Records whose entity has no QUAKED definition anywhere are reported, never
silently kept.  Needs PyYAML.
"""
from __future__ import annotations

import argparse
import glob
import os
import re
import struct
import sys
from collections import Counter, defaultdict

import yaml

GAMES = [("h2", "Hexen II"), ("portals", "Portal of Praevus"), ("hw", "HexenWorld")]
QUAKED = re.compile(r"/\*QUAKED\s+(\S+)\s+\([^)]*\)\s*(?:\?|\([^)]*\)\s*\([^)]*\))?([^\n]*)\n", re.S)


def read_quaked(hc_root: str) -> dict[str, dict]:
    """Collect the games that declare each (bit, name) pair, in game order."""
    out: dict[str, dict] = {}
    for sub, game in GAMES:
        for path in sorted(glob.glob(os.path.join(hc_root, sub, "*.hc"))):
            with open(path, encoding="latin1") as f:
                text = f.read()
            for m in QUAKED.finditer(text):
                name, flagline = m.group(1), m.group(2)
                rec = out.setdefault(name, {"games": [], "flags": defaultdict(list)})
                if game in rec["games"]:
                    continue
                rec["games"].append(game)
                for bit, label in enumerate(flagline.split()):
                    if label.lower() != "x":
                        rec["flags"][bit, label].append(game)
    return out


def read_counts(paks: list[str]) -> dict[str, dict[str, int]]:
    """{classname: {map: count}} from every maps/*.bsp inside the given paks."""
    counts: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for pak in paks:
        with open(pak, "rb") as f:
            data = f.read()
        magic, dirofs, dirlen = struct.unpack_from("<4sii", data, 0)
        if magic != b"PACK":
            sys.exit(f"{pak}: not a pak file")
        for i in range(dirlen // 64):
            raw, ofs, _ = struct.unpack_from("<56sii", data, dirofs + i * 64)
            name = raw.split(b"\0")[0].decode("latin1")
            if not (name.startswith("maps/") and name.endswith(".bsp")):
                continue
            eofs, elen = struct.unpack_from("<ii", data, ofs + 4)  # lump 0: entities
            ents = data[ofs + eofs: ofs + eofs + elen].decode("latin1")
            for cn in re.findall(r'"classname"\s+"([^"]+)"', ents):
                counts[cn][name[5:]] += 1
    return counts


def derive(name: str, q: dict, counts: dict, old_flags: list) -> dict:
    # A single label can mean two bits (trigger_teleport's "inactive"),
    # and different games can name the same bit differently.
    descs = defaultdict(dict)
    for f in old_flags or []:
        descs[f["name"]][str(f.get("bit"))] = f.get("desc", "")
    occurrences = Counter(label for bit, label in q["flags"])
    flags = []
    for (bit, label), games in sorted(q["flags"].items()):
        by_bit = descs[label]
        desc = by_bit.get(str(bit), "")
        if occurrences[label] == 1 and len(by_bit) == 1 and str(bit) not in by_bit:
            desc = next(iter(by_bit.values()))
        flag = {"bit": str(bit), "value": str(1 << bit), "name": label, "desc": desc}
        if games != q["games"]:
            flag["games"] = games
        flags.append(flag)
    top = sorted(counts.get(name, {}).items(), key=lambda kv: (-kv[1], kv[0]))[:3]
    return {"games": q["games"], "spawnflags": flags,
            "ravenMaps": [{"map": m, "count": c} for m, c in top]}


def compare(rec: dict, want: dict) -> list[str]:
    diffs = []
    if rec.get("games") != want["games"]:
        diffs.append(f"games {rec.get('games')} -> {want['games']}")

    def signature(flags):
        return [(str(f.get("bit")), str(f.get("value")), f.get("name"), f.get("games"))
                for f in flags or []]

    have = signature(rec.get("spawnflags"))
    need = signature(want["spawnflags"])
    if have != need:
        diffs.append(f"spawnflags {have} -> {need}")
    have_m = [(r.get("map"), r.get("count")) for r in rec.get("ravenMaps") or []]
    need_m = [(r["map"], r["count"]) for r in want["ravenMaps"]]
    if have_m != need_m:
        diffs.append(f"ravenMaps {have_m} -> {need_m}")
    return diffs


class Dumper(yaml.SafeDumper):
    pass


def _str(dumper, s):
    style = "|" if "\n" in s else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", s, style=style)


Dumper.add_representer(str, _str)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--hc", required=True, help="the game code's hc/ directory")
    ap.add_argument("--pak", action="append", default=[], help="a retail .pak (repeat)")
    ap.add_argument("--data", default="data/entities.yaml")
    ap.add_argument("--write", action="store_true", help="rewrite the derived fields")
    args = ap.parse_args(argv)

    quaked = read_quaked(args.hc)
    if not quaked:
        sys.exit(f"no QUAKED definitions under {args.hc}/{{h2,portals,hw}}")
    counts = read_counts(args.pak)
    with open(args.data) as f:
        records = yaml.safe_load(f)

    problems = 0
    for rec in records:
        name = rec["name"]
        q = quaked.get(name)
        if q is None:
            print(f"{name}: no QUAKED definition in any game code")
            problems += 1
            continue
        want = derive(name, q, counts, rec.get("spawnflags"))
        if not args.pak:
            want["ravenMaps"] = rec.get("ravenMaps") or []
        for d in compare(rec, want):
            print(f"{name}: {d}")
            problems += 1
        if args.write:
            rec.update(want)
            if not rec["spawnflags"]:
                rec.pop("spawnflags")
            if not rec["ravenMaps"]:
                rec.pop("ravenMaps")

    if args.write:
        with open(args.data) as f:
            header = "".join(l for l in f if l.startswith("#"))
        with open(args.data, "w") as f:
            f.write(header + "\n")
            yaml.dump(records, f, Dumper=Dumper, sort_keys=False, allow_unicode=True, width=100)
        print(f"wrote {args.data}")
        return 0
    print(f"{len(records)} records, {problems} mismatch(es)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
