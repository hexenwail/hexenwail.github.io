---
title: "Your first HexenC mod: compile progs.dat"
description: "Give one map low gravity, build both Hexen II programs and prove the server loaded your copies."
weight: 60
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1 (h2ded, 487e0b9), jsHexen2-hcc 1.0.6 and retail Hexen II on x86-64 Linux; server console, not client play"
authors: ["Editor"]
entities: ["worldspawn", "func_button"]
tags: ["hexenc", "setup"]
---

Make jumps last longer on `demo1` without changing the map or the engine.
HexenC is the language of the game rules. Its compiler turns `.hc` files into
bytecode that the server runs. We'll watch the server set gravity to `240`
instead of `800`, then load a second map to check that the change stays local.

## Set up a private game directory

Use Bash on x86-64 Linux with Python 3, Nix with flakes enabled and a Git
checkout of [Hexenwail at the tested revision](https://github.com/hexenwail/hexenwail/tree/487e0b9bab22afee0ad18fc6296d36bf602ab60f).
Start **at the checkout root** and keep the same terminal open throughout.
Change `$HOME/hexen2` below to your retail installation, not the demo. Stop if
any command fails.

```bash
hcc=$(nix build .#jshexen2-hcc --no-link --print-out-paths)
server=$(nix build .#h2ded --no-link --print-out-paths)
lab=$(mktemp -d)
echo "$lab"
mkdir -p "$lab/game/data1" "$lab/game/moon"
ln -s "$HOME/hexen2/data1/"pak{0,1}.pak "$lab/game/data1/"
cp gamecode/res/h2/strings.txt "$lab/game/data1/"
cp -R gamecode/hc/h2 "$lab/src"
```

`game` is the base directory. `moon` is our mod, **beside** `data1`, not
inside it. The links let the server read your maps without copying the PAKs.
The two PAKs alone aren't enough: without the loose `strings.txt` the server
stops at `Host_LoadStrings`. Edit only the copy in `src`.

### Keep the second program in play

Most maps run `progs.dat`. A list inside retail `pak0.pak` selects
`progs2.dat` for others, including `eidolon`. A mod with its own `progs.dat`
can't rely on a lower-priority `data1` list. Without the list in `moon`,
`eidolon` loaded the wrong program in our test and reported missing spawn
functions, even though `status` showed the right map!

Extract just that list from your own PAK into the mod. Keep it local.

```bash
python3 - "$lab/game" <<'PY'
from pathlib import Path
import struct, sys
root = Path(sys.argv[1])
with (root / 'data1/pak0.pak').open('rb') as pak:
    magic, start, size = struct.unpack('<4sII', pak.read(12))
    if magic != b'PACK':
        sys.exit('Not a PAK')
    pak.seek(start)
    for name, offset, length in struct.iter_unpack('<56sII', pak.read(size)):
        if name.rstrip(b'\0') == b'maplist.txt':
            pak.seek(offset)
            (root / 'moon/maplist.txt').write_bytes(pak.read(length))
            break
    else:
        sys.exit('No maplist.txt in this PAK')
PY
```

## Compile and run before editing

Define two shell commands so you can repeat exactly the same experiment.
The parentheses keep the compiler's directory change local. Only install the
pair if both compiles succeed.

```bash
compile() {
  (cd "$lab/src" &&
    "$hcc/bin/jshexen2-hcc" -quiet &&
    "$hcc/bin/jshexen2-hcc" -quiet -name progs2.src &&
    cp progs.dat progs2.dat "$lab/game/moon/")
}
checkmoon() {
  printf 'map demo1\nwait 1\nstatus\nsv_gravity\npath\nmap eidolon\nwait 1\nstatus\nsv_gravity\n' |
    ENGINE="$server/bin/h2ded" tools/serve.sh "$lab/out" "$lab/game" -noportals -game moon -ip 127.0.0.1 &&
    grep -E 'Gamecode:|map:|sv_gravity|/moon$|No spawn' "$lab/out/qconsole.log"
}
compile && checkmoon
```

At this revision both compiles already warn about a callback in `imp.hc`.
Look for **two** `object file` lines. `serve.sh` starts a fresh dedicated
server on loopback, replaces `$lab/out` (including its test profile) on each
run and quits for you. The full log is in `$lab/out/qconsole.log`.

Check that `Gamecode:` names `moon/progs.dat` for `demo1` and
`moon/progs2.dat` for `eidolon`. Both maps should report `"sv_gravity" is
"800"`. If not, check the `path` output: `moon` must come before `data1`.
`-noportals` keeps the mission pack out of the experiment.

## Change the rule

Open `$lab/src/world.hc` in your editor (use the temporary path printed
above). `worldspawn` runs as the map starts. Find the special case for
`maps/mgtowers.bsp` that sets gravity to `100`. **Between its closing brace
and the `else` that sets gravity to `800`**, insert these two lines:

```c
    else if (self.model == "maps/demo1.bsp")
        cvar_set ("sv_gravity", "240");
```

Here `self` is the world entity, so its model is the BSP path. The existing
final `else` restores normal gravity on other ordinary maps. Save and run:

```bash
compile && checkmoon
```

| Map | Program under `moon/` | Before | After |
|---|---|---:|---:|
| `demo1` | `progs.dat` | 800 | **240** |
| `eidolon` | `progs2.dat` | 800 | 800 |

Those are the server readings from the test. Typing `sv_gravity 240` yourself
would hide a failed edit; querying `sv_gravity` without a value lets the map
show you what it set. To undo, remove the two lines and rebuild. Save your
edited source somewhere permanent before the temporary directory is cleared.
Nothing was installed in your regular game.

## Find your next edit

- **Build order:** the first line of `progs.src` names the output; the rest
  lists sources in order. Compare `progs2.src`: both include `world.hc`, but
  only the second compiles `eidolon.hc`. Add shared rules to both builds.
- **Declarations:** `global.hc` and `entity.hc` describe globals and entity
  fields; `builtin.hc` declares engine calls and `proto.hc` declares functions
  used before their bodies. For a [button](/reference/func_button/), find
  `func_button` in `buttons.hc` and follow `self.touch` to `button_touch` to
  see how a map entity gets its behaviour.
- **Coming from QuakeC:** the `self` and callback pattern is familiar, but
  a Quake compiler isn't a substitute. HexenC adds syntax such as
  `thinktime self : 0.1;` to schedule a think after a delay. See `client.hc`
  for examples and for class handling via `self.playerclass`. Use Hexen II's
  field definitions and builtins, not a Quake mod's declarations.
- **Other games:** `gamecode/hc/portals` is a separate mission-pack tree,
  not the source of `progs2.dat`. HexenWorld and Siege use `hcc-hw` instead.
  See the [compiler recipes](https://github.com/hexenwail/hexenwail/blob/487e0b9bab22afee0ad18fc6296d36bf602ab60f/gamecode/COMPILE)
  before switching trees.
