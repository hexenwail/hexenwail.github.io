---
title: "Building progs.dat and progs2.dat"
description: "Compile HexenC, change gravity and the jump sound, light a barrel, chain two barrel breaks with a delay, drop mana, change helmet repairs and check which program each map loads."
weight: 60
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Linux x86-64: Hexenwail 0.8.1.6 client (ZIP with NixOS loader and libraries) and h2ded, jsHexen2-hcc 1.0.6, retail Hexen II. Jump sound (SDL disk capture), reward drop, two-second barrel chain and helmet repairs: 0.8.1.6 sources with the 0.8.1.8 Linux client (Nix). Windows: jsHexen2-hcc 1.0.6 under Wine 11.0, Hexenwail 0.8.1.4 sources and Windows ZIP; compile only."
authors: ["Editor"]
entities: ["worldspawn", "func_button", "obj_barrel", "item_mana_blue", "obj_barrel_indestructible", "item_mana_green", "item_armor_helmet"]
tags: ["hexenc", "setup"]
---

HexenC compiles to bytecode that the server runs, even in single-player.
Lower gravity on `demo1`, [try the jump in Blackmarsh](#jump-test) and
check that `eidolon` still loads its own program with normal gravity.
To build just the two programs without Nix or retail data, skip to
[the Windows compiler](#windows).
In the same lab, [give jumps a two-note sound](#jump-sound),
[light one of two identical barrels](#model-light),
[make a barrel drop blue mana](#reward-drop),
[break two barrels two seconds apart with one punch](#event-chain) or
[change how helmets repair armor](#helmet-repairs).

## Set up a private game directory

Use Bash on x86-64 Linux with Python 3, Nix with flakes enabled and a Git
checkout of [Hexenwail 0.8.1.6](https://github.com/hexenwail/hexenwail/tree/0.8.1.6).
Start **at the checkout root** and keep the same terminal open throughout.
Change `$HOME/hexen2` below to your retail installation, not the demo. Stop if
any command fails.

```bash
hcc=$(nix build .#jshexen2-hcc --no-link --print-out-paths)
server=$(nix build .#h2ded --no-link --print-out-paths)
lab=$(mktemp -d)
echo "$lab"
mkdir -p "$lab/game/data1" "$lab/game/moon"
cp "$HOME/hexen2/data1/"pak{0,1}.pak "$lab/game/data1/"
cp gamecode/res/h2/strings.txt "$lab/game/data1/"
cp -R gamecode/hc/h2 "$lab/src"
```

`game` is the base directory. `moon` is our mod, **beside** `data1`, not
inside it. Copy the PAKs rather than linking back to your home directory:
`serve.sh` hides it when Bubblewrap is installed. Without the loose
`strings.txt` the standalone server stops at `Host_LoadStrings`.
Edit only the copy in `src`.

### Selecting progs2.dat with maplist.txt {#keep-the-second-program-in-play}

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
    grep -E 'Gamecode:|map:|sv_gravity|/(moon|data1)$|No spawn' "$lab/out/qconsole.log"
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

### Try the jump in the Linux client {#jump-test}

Extract the [0.8.1.6 Linux x86-64 ZIP](https://github.com/hexenwail/hexenwail/releases/tag/0.8.1.6) into
`$lab/game` so `linux-x86_64` sits beside `moon`. Leave the bundled
programs in place. Define this command and run it once **before** editing:

```bash
playmoon() {
  local profile
  profile=$(mktemp -d "$lab/profile.XXXXXX") || return
  "$lab/game/linux-x86_64/bin/hexenwail" -basedir "$lab/game" \
    -userdir "$profile" -condebug -window -nosound -noportals -game moon +map demo1
  grep -E 'Gamecode:|sv_gravity|No spawn' "$profile/qconsole.log"
}
playmoon
```

1. In Blackmarsh, stay at the start and tap **/** to jump. In this fresh
   profile **Space** crouches. Watch the statue by the ramp.
2. Open the console with the backtick key and enter `sv_gravity` **without
   a number**. Expect `800` before the edit and `240` after it.
3. Enter `map eidolon`. Once it loads, open the console again and enter
   `sv_gravity`. Expect `800` both times. Enter `quit`.

Back in the terminal, look for `moon/progs.dat` followed by
`moon/progs2.dat` in the `Gamecode:` lines. Gravity alone can't prove
the second program loaded: both builds include `world.hc`.

## Change the rule

Open `$lab/src/world.hc` in your editor (use the temporary path printed
above). [`worldspawn`](/reference/worldspawn/) runs as the map starts. Find the special case for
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

If you tried the [jump test](#jump-test), run `playmoon` again. This time
you should rise high enough to look down on the statue’s head and stay in
the air noticeably longer. If the jump hasn't changed, check the program
path and rebuild rather than setting `sv_gravity 240` by hand.

To undo, remove the two lines and rebuild. Save your edited source somewhere
permanent before the temporary directory is cleared. Nothing was installed
in your regular game.

## Play a custom WAV when you jump {#jump-sound}

In the Linux lab, make a rising two-note chirp. This writes a mono,
8-bit PCM WAV at 22,050 Hz inside `moon`, leaving the original grunt intact.

```bash
mkdir -p "$lab/game/moon/sound/player"
python3 - "$lab/game/moon/sound/player/lift.wav" <<'PY'
import math, sys, wave
with wave.open(sys.argv[1], 'wb') as w:
    w.setparams((1, 1, 22050, 0, 'NONE', ''))
    for hz in (660, 990):
        w.writeframes(bytes(round(128 + 80 * math.sin(math.tau * hz * i / 22050))
                            for i in range(4410)))
PY
```

In `$lab/src/precache.hc`, **after** the line that precaches
`player/paljmp.wav`, add:

```c
precache_sound ("player/lift.wav");
```

This registers the sound at map load. Both calls use paths relative to
`sound/`. In `$lab/src/client.hc`, find `PlayerJump` and change only the
`player/paljmp.wav` line to:

```c
sound (self, CHAN_JUMP, "player/lift.wav", 1, ATTN_NORM);
```

Keep the old precache: `impulse.hc` still uses the grunt. The Assassin
has a separate jump sound.

Redefine [playmoon](#jump-test) by pasting the function again **without
`-nosound`**. Run `compile && playmoon`. At the Blackmarsh start, tap
**/** as the Paladin. Expect two rising notes at takeoff instead of the
grunt. We recorded 660 Hz followed by 990 Hz, each lasting 0.2 seconds.
If it's quiet, enter `soundlist` in the console and look for
`player/lift.wav`. That checks loading, not whether you triggered the jump.

Quit, put `player/paljmp.wav` back in `PlayerJump`, remove the added
precache line and run `compile`. You can now delete `lift.wav`.

## Light one barrel in Blackmarsh {#model-light}

Use the Linux setup above. Append this to `$lab/src/barrel.hc`. Blackmarsh
already precaches `models/barrel.mdl`, so you can try the effect without
installing a model or rebuilding the map.

```c
float pimpmodel(entity ref, vector colour) : 111;

void lamp_pair()
{
    entity second;
    setmodel(self, "models/barrel.mdl");
    setorigin(self, '-870 -1924 0');
    self.view_ofs = '0 0 20';
    self.max_health = 100;
    self.spawnflags = 8;
    pimpmodel(self, '0.1 1 0.1');

    second = spawn();
    setmodel(second, self.model);
    setorigin(second, '-808 -1986 0');
    second.spawnflags = 80;
    pimpmodel(second, '0 0 0');
}
```

Run `compile && playmoon`. Stay at the start, open the console and enter
`create lamp_pair`. Close the console. The left barrel casts a green light;
the right one doesn't. `self.max_health` sets the light radius here, and
`view_ofs` lifts its centre 20 units off the ground.

The first call turns on lighting (`8`) for the **model**. The second
passes the **right barrel itself**, with `16` (this entity only) plus `64`
(no dynamic light). Passing a hidden controller instead would exempt the
controller, not the barrel.

To see the difference, change only `second.spawnflags`. Quit, rebuild and
run `create lamp_pair` again for each value. In `r_dlightinfo`, look for
`ent=models/barrel.mdl` at the two positions, not the total for the level.

| Value | Which barrels cast light? |
| --- | --- |
| `80` | Left only, at `(-870,-1924,20)` |
| `16` | Both. The second light is at `(-808,-1986,0)` |
| `64` | Neither. The exclusion now applies to the whole model |

This is a local Hexenwail client effect. A dedicated server won't send these
[model overrides](https://github.com/hexenwail/hexenwail/blob/master/docs/MODELPIMP.md)
to players. Remove the added block and rebuild to undo the exercise.

## Make one barrel drop blue mana {#reward-drop}

An ordinary [barrel](/reference/obj_barrel/) can already hold supplies.
Here we'll give just one barrel a different rule: one hit breaks it,
releasing [blue mana](/reference/item_mana_blue/) instead of risking a
swarm of rats. Append this to `$lab/src/barrel.hc` in the Linux lab:

```c
void reward_break()
{
    LooseDropOne(LOOSE_MANA_BLUE, 15, 0, 0);
    chunk_death();
}

void reward_barrel()
{
    setorigin(self, '-876 -1992 8');
    obj_barrel();
    self.health = 1;
    self.th_die = reward_break;
}
```

`obj_barrel()` sets up the normal barrel, so replace its `th_die` callback
**after** that call. `LooseDropOne` in `items.hc` creates a pickup worth
15 mana before `chunk_death()` breaks the barrel apart. The last two
arguments are the drop index and starting angle. The first item (index
`0`) pops straight up.

Run `compile && playmoon`. Stay at the Blackmarsh start and enter
`create reward_barrel` in the console. Close it and punch the barrel
with **Ctrl**. Watch for the blue crystal, then walk through it. Look for
**You have the Blue Mana** and check that the blue counter goes from
`000` to `015` on a fresh Paladin. Quit, remove both functions and run
`compile` to undo.

## Break two barrels with one punch {#event-chain}

Give a [wooden barrel](/reference/obj_barrel/) a two-second fuse leading
to an [indestructible barrel](/reference/obj_barrel_indestructible/).
Punching the second barrel won't break it, but our code can. Append this
standalone block to `$lab/src/barrel.hc` in the Linux lab:

```c
.entity fuse_end;

void fuse_finish()
{
    LooseDropOne(LOOSE_MANA_GREEN, 15, 0, 0);
    chunk_death();
}

void fuse_start()
{
    entity second;
    second = self.fuse_end;
    second.think = fuse_finish;
    thinktime second : 2;
    chunk_death();
}

void fuse_pair()
{
    entity first;
    setorigin(self, '-876 -1992 8');
    obj_barrel();
    self.health = 1;
    self.th_die = fuse_start;

    first = self;
    first.fuse_end = spawn();
    self = first.fuse_end;
    setorigin(self, '-808 -1986 8');
    obj_barrel_indestructible();
    self = first;
}
```

1. Run `compile && playmoon`. Stay at the Blackmarsh start, facing
   straight ahead. Enter `create fuse_pair` in the console and close it.
   Wait a few seconds. Both barrels should stay intact.
2. As the Paladin, tap **Ctrl** once. The near barrel breaks immediately.
   Keep still: **two seconds later** the banded barrel on the right breaks
   and a [green mana crystal](/reference/item_mana_green/) pops out.
3. Walk through the crystal. Expect **You have the Green Mana** and
   `015` on the green counter.

The dot in `.entity fuse_end` gives each first barrel a field to remember
its partner. `fuse_pair` switches `self` to that partner just to set it up,
then restores it. The punch calls `fuse_start` on the first barrel.
Schedule `fuse_finish` on **the second** before `chunk_death()` removes
the first. When the timer fires, `self` is the second barrel, so the mana
appears there. Breaking it ends the chain.

To undo, quit, remove the whole block including `.entity fuse_end;` and
run `compile && playmoon`. Now `create fuse_pair` should report
`Could not find spawn function`.

## Make a helmet repair up to 12 points {#helmet-repairs}

Run `compile && playmoon` **before editing**. At the Blackmarsh start,
look straight ahead and enter `create item_armor_helmet` in the console.
Close it, walk over the helmet and hold **Tab** to read its durability.
Back up to the start without turning and repeat twice. All three helmets
disappear, each says **You have the Helmet** and the number stays at
**+20** after the first pickup. Quit.

In `$lab/src/items.hc`, find `armor_touch`. In the
branch for [`item_armor_helmet`](/reference/item_armor_helmet/), replace
just `other.armor_helmet = 20;` with:

```c
if (other.armor_helmet >= 20)
    return;
other.armor_helmet += 12;
if (other.armor_helmet > 20)
    other.armor_helmet = 20;
```

`other` is the player. Adding to the existing value preserves what's left
of a worn helmet. The early `return` matters: even if the number doesn't
change, the rest of `armor_touch` hides the pickup (`self`) and fires its
targets.

Run `compile && playmoon` and repeat. Expect **+12**, then **+20**, not
**+24**. The third helmet stays on the ground with no pickup message.
To undo, restore the single assignment and run `compile`.

## Compile both programs on Windows {#windows}

1. Extract the [jsHexen2-hcc 1.0.6 Windows ZIP](/files/#jshexen2-hcc).
   Copy `jsHexen2-hcc-1.0.6\hcc.exe` into a new `C:\hclab` folder. This
   is KoMiKoZa’s compiler, not Hexenwail’s patched `hcc` or the `hcc.exe`
   in the Hammer of Thyrion utilities.
2. Extract the [Hexenwail 0.8.1.4 source ZIP](https://github.com/hexenwail/hexenwail/archive/refs/tags/0.8.1.4.zip).
   Copy the whole `gamecode\hc\h2` folder to `C:\hclab\h2`. Both `progs.src`
   and `progs2.src` should be directly inside `h2`.
3. Open **Command Prompt** (`cmd.exe`) and run:

```bat
cd /d C:\hclab\h2
..\hcc.exe -quiet && ..\hcc.exe -quiet -name progs2.src
dir progs*.dat
```

Check for two `object file` lines pointing into `C:\hclab\h2`. Both builds
warn about a callback in `imp.hc` at line 1156. With the unedited sources,
`progs.dat` (810,612 bytes) and `progs2.dat` (761,780 bytes) matched the
SHA-256 of their counterparts in `gamecode\data1` in the
[0.8.1.4 Windows ZIP](https://github.com/hexenwail/hexenwail/releases/tag/0.8.1.4).
This comparison used Wine, not a native Windows game session.

To try the [gravity edit](#change-the-rule), change `C:\hclab\h2\world.hc`
and repeat the commands. Keep both programs in the work folder, not in
your installed game. As in the [0.8.1.4 build instructions](https://github.com/hexenwail/hexenwail/blob/0.8.1.4/gamecode/COMPILE),
run from `h2` rather than using `-src`, which embeds the source path in
the bytecode.

## Source files and compilers {#find-your-next-edit}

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
  See the [compiler recipes](https://github.com/hexenwail/hexenwail/blob/0.8.1.6/gamecode/COMPILE)
  before switching trees.

## Why a HexenWorld effect changes between versions {#hexenworld-effects}

The reconstructed HexenWorld 0.15 code and Raven’s later source release
swap the values of two effects. Check both before copying a number from
an old mod.

Extract the [historical HexenC archive](/files/#hcode-archive) outside
your game. In `hcode_archive/`, open `hw-v0.15_to_hw-v0.15.1.diff` or
compare the two `constant.hc` files directly on Linux:

```sh
grep -E 'EF_BRIGHTFIELD|EF_ONFIRE' hw-0.15/constant.hc hw-src-release/constant.hc
```

| Effect | 0.15 | Raven |
|---|---|---|
| `EF_BRIGHTFIELD` | 1 | 1024 |
| `EF_ONFIRE` | 1024 | 1 |

If an old mod sets bit `1024` for fire, copying that number into
[Hammer of Thyrion 1.29b](/files/#hot-gamecode) selects the bright field
instead. Use `EF_ONFIRE`. In `gamecode-1.29b/hc/hw/constant.hc` it’s `1`,
matching Raven’s source.
