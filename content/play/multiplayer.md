---
title: "Multiplayer"
description: "Hexen II's own multiplayer and HexenWorld: how to host, how to join, and what each needs."
weight: 55
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.6 on Linux: offline CronosBot deathmatch on ravdm1; local co-op joins with h2ded and hwsv; two local HexenWorld clients, arena changes, time and frag limits; custom rotation and return to stock at the time limit. HexenWorld mods: collection and standalone checksums, files, guides and bindings, not live matches."
---

Hexen II has two kinds of multiplayer, and they do not mix: a server of one kind cannot take
players of the other.

| | Hexen II multiplayer | HexenWorld |
|---|---|---|
| What it is | the game's own deathmatch and co-op, as shipped | Raven's later QuakeWorld-style fork, built for play over the internet |
| Extra data | none | [Free `hw/pak4.pak`](/files/#hexenworld-pakfiles) |
| Default port | 26900 (UDP) | 26950 (UDP) |
| Join from the console | `connect host` | `connect hw://host:26950` |

The table and menus refer to Hexenwail. Using the client listed in the
[server directory](/community/servers/)? See [Hammer of Thyrion](#hammer-of-thyrion).
Choosing what to play? [Browse releases by mode](/maps/#by-mode), from
[co-op](/maps/#by-mode-co-op) to [capture the flag](/maps/#by-mode-capture-the-flag).

## Hexen II multiplayer

**Playing alone?** [Start an offline CronosBot match](/maps/cronosbot/#play-offline-on-linux)
on Atrium of Immolation. No port forwarding or HexenWorld files needed.

**Host** from **Multiplayer → New Game**: choose the map and the rules, and the game starts
with you in it. Players outside your network need UDP port 26900 forwarded to you.

**Join** from **Multiplayer → Join a Game → TCP/IP**, and type the host's address. Or, in
the console:

```
connect 192.0.2.10
```

## HexenWorld

**Hexenwail includes the client, not the game data.** Start with your
[complete retail `data1` folder](/play/engines/#where-the-files-go), including
`pak0.pak` and `pak1.pak`. The free demo isn't enough. Using
[Hammer of Thyrion](#hammer-of-thyrion)? Its HexenWorld packages already
include the same `pak4.pak`, so skip this download.

1. Download [HexenWorld 0.15 game data](/files/#hexenworld-pakfiles).
   The listed SHA-256 is for `hexenworld-pakfiles-0.15.tgz`, not the PAK inside.
2. Put the TGZ in the folder **containing** `data1`. Open a terminal there
   and run `tar -xzf hexenworld-pakfiles-0.15.tgz`, or unpack it there with
   an archive manager. The archive already contains `hw/`.
3. Check that `hw/pak4.pak` (10,780,245 bytes) sits alongside `data1/pak0.pak`.
   If you see `hw/hw/pak4.pak`, move the PAK up one level.
4. Pick a [server](/community/servers/) and install any mod it lists.
   Check [which package to use](#hexenworld-mods) with the host.
   Hexenwail selects the mod when you connect.

**Join** from **Multiplayer → Join a Game → HexenWorld → Connect to address...**
and enter the server's `host:port`. Or open the console with the key below
**Esc** and use the directory's Hexenwail command. Replace this example
address with the server's actual address:

```
connect hw://192.0.2.10:26950
```

`Server cannot send skins/base.pcx` is a skin warning, not a failed
connection. Look for `HexenWorld signon complete:` followed by the map
name, for example `hwdm1`.

The [`hw://` prefix](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/USAGE.md#multiplayer)
selects HexenWorld directly. Without a prefix, Hexenwail tries Hexen II first.
Don't use FTEQW to join these servers: [FTE's own guide](https://fte.triptohell.info/readme#hexen2)
says its Hexen II multiplayer is incompatible with other engines.

### Joining with Hammer of Thyrion {#hammer-of-thyrion}

The [public server directory](/community/servers/) records successful joins
with **Hammer of Thyrion 1.5.9**. Unlike Hexenwail, it uses a separate client.
These HexenWorld packages already include `hw/pak4.pak`.

| Platform | Downloads | Client (OpenGL or software) |
|---|---|---|
| Linux x86-64 | [Base TGZ](/files/#uhexen2-linux) **and** [HexenWorld TGZ](/files/#uhexen2-hw-linux) | `./glhwcl` or `./hwcl` |
| Linux 32-bit x86 | [Base TGZ](/files/#uhexen2-linux-i586) **and** [HexenWorld TGZ](/files/#uhexen2-hw-linux-i586) | `./glhwcl` or `./hwcl` |
| Windows x86-64 | [Base ZIP](/files/#uhexen2) **and** [HexenWorld ZIP](/files/#uhexen2-hw) | `glhwcl.exe` or `hwcl.exe` |
| Windows 32-bit | [Base ZIP](/files/#uhexen2-win32) **and** [HexenWorld ZIP](/files/#uhexen2-hw-win32) | `glhwcl.exe` or `hwcl.exe` |
| Mac OS X | [One ZIP](/files/#uhexen2-macos) (untested on current macOS) | `HexenWorld Client gl.app` or `HexenWorld Client.app` |

1. [Install the base game](/play/engines/#hammer-of-thyrion). On Linux
   and Windows, extract the add-on into the same parent folder as the base
   archive so `hexen2-1.5.9` contains **both** `data1` and `hw`.
2. Pick a [public server](/community/servers/) and install any mod listed
   for it. For a first game without a mod, try DarkRavager DM.
3. Start the client above, not `hwsv`. Open the console with `~` and use
   the directory's **Hammer of Thyrion** command. Unlike Hexenwail, this
   client takes the address and port **without** the `hw://` prefix.

### Which HexenWorld mods do I need? {#hexenworld-mods}

Check the [server listing](/community/servers/) first. If it names
[Siege](/maps/siege/#install-and-join) or
[Rival Kingdoms](/maps/rival-kingdoms/#install-and-join), follow that mod's instructions.
You don't need the whole collection. If your host mentions **HWCycle**,
you need **nothing extra** for map rotation. `hwcycle/readme.txt` says
both `hwprogs.dat` and `strings.txt` are for the server. Don't replace
anything in `hw/`.

For these games, ask the host which release to use. The links give
**standalone** installation steps and first-round controls:

- [HexArena](/maps/hexarena/#install-and-join): join the duel queue.
  [hexarena.tgz](/files/#hexarena) saves renaming files on Linux.
- [DungeonBreak](/maps/dungeonbreak/#install-and-join): pick a side and free prisoners.
  Get [dungeonbreak.tgz](/files/#dungeonbreak).
- [HexenWorld CTF](/maps/hexenworld-ctf/#install-and-join): join a team and capture the flag.
  [hwctf.tgz](/files/#hexenworld-ctf) has 11 maps. If the host uses `towerctf`,
  take the `hwctf/` folder from the collection instead.

#### Using the hexenworld.org collection

If the host uses the [collection ZIP](/files/#hexenworld-mods) instead,
take the client files from **one** folder. The ZIP also contains regular
Hexen II mods.

1. Beside `data1/` and `hw/`, create `hexarena/`, `db/` or `hwctf/`.
   Keep the lowercase name. `h2ctf/` is [HexDev CTF](/maps/hexdev-ctf/),
   not `hwctf/`.
2. Open that same folder inside the ZIP. Copy `maps/`, `gfx/`, `models/`,
   `sound/` and `strings.txt` into your new folder. For `db/`, copy `midi/`
   too. Leave out the server's `hwprogs.dat` and the old startup and
   configuration files to keep your controls.
3. Check for `hexarena/maps/ksha1.bsp`, `db/maps/canyon.bsp` or
   `hwctf/maps/hwctf_temple.bsp`, then [join the host](#hexenworld).
   If you see `hexarena/hexarena/maps/`, move the inner folder's contents
   up one level.

For example, on Linux with the ZIP beside `hw/`, this extracts just the
HexArena player files, creating `hexarena/` for you:

```sh
unzip h2_hexenworld_dot_org_mods.zip 'hexarena/maps/*' 'hexarena/gfx/*' \
  'hexarena/models/*' 'hexarena/sound/*' 'hexarena/strings.txt'
```

The original guides are `hexarena/hexarena.txt`, `db/readme.txt` and
`hwctf/readme.txt` inside the ZIP. Skip the installers they mention.

### Bind the grappling hook {#grappling-hook}

For [DungeonBreak](/maps/dungeonbreak/#start-a-round) and
[HexenWorld CTF](/maps/hexenworld-ctf/#start-a-round), you can get the
hook without loading someone else's key settings. Both releases use
the same press and release commands in `db/hook.cfg` and
`hwctf/autoexec.cfg`.

After joining, open the console and type `bind g` to check whether **G**
is free. If it already has a job, choose another unused key. Enter these
lines one at a time, substituting your key on the last line:

```
alias +hwgrapple "impulse 98; wait; impulse 96"
alias -hwgrapple "impulse 95"
bind g "+hwgrapple"
```

Aim at a wall and hold the key. Once detached, enter `impulse 243` to
switch hook types. Use `unbind g` (or your chosen key) to remove the
binding when done. Re-enter the aliases after restarting the client.

## Dedicated servers

The host runs a separate program without joining as a player. Use
`h2ded` for Hexen II or `hwsv` for HexenWorld. The desktop ZIPs don't
include either server.

### Host a co-op game on Linux {#host-coop}

Start with the [retail game folder](/play/engines/#where-the-files-go).
For HexenWorld, add [hw/pak4.pak](#hexenworld) on the host **and** the
players' machines. It doesn't contain `hwprogs.dat`. The bundled server
below supplies that game code if it's missing. Players don't need it.

Use a terminal with Nix and flakes enabled. In the
[0.8.1.6 source folder](https://github.com/hexenwail/hexenwail/tree/0.8.1.6),
run **one** of the following pairs of commands. Replace `"$HOME/hexen2"`
with the folder **containing** `data1`. Keep `+map` last so the co-op
settings apply to the first level.

**Hexen II** (four slots):

```sh
nix build .#h2ded-bundled -o result-h2ded
./result-h2ded/bin/h2ded -basedir "$HOME/hexen2" -userdir "$PWD/h2-server" \
  -noportals -dedicated 4 -ip 127.0.0.1 +deathmatch 0 +coop 1 +map demo1
```

**HexenWorld**:

```sh
nix build .#hwsv-bundled -o result-hwsv
./result-hwsv/bin/hwsv -basedir "$HOME/hexen2" -userdir "$PWD/hw-server" \
  -ip 127.0.0.1 +deathmatch 0 +coop 1 +map demo1
```

The two `-userdir` paths keep the servers' settings and logs separate
from the player's. Leave the terminal open. Start Hexenwail on the same
machine, open the console and enter the matching command:

| Server | Client console |
| --- | --- |
| `h2ded` | `connect h2://127.0.0.1:26900` |
| `hwsv` | `connect hw://127.0.0.1:26950` |

In the **server terminal**, enter `status` to see who joined. In the
HexenWorld client, `status` gives `Bad user command` instead. If the
server says `Terminal input not available`, start it in an interactive
terminal without piping input to it.

Enter `disconnect` in the game to leave without stopping the server.
Enter `quit` in the server terminal to stop hosting.

On [HexenWorld co-op](https://github.com/hexenwail/hexenwail/blob/0.8.1.6/USAGE.md#multiplayer),
exits take everyone to the next map without Hexen II's hub saves. A
warning about the **255-sound limit** means some sounds won't play,
not that the server has stopped.

### Host a HexenWorld deathmatch on Linux {#host-deathmatch}

Follow the [HexenWorld co-op setup](#host-coop) through
`nix build .#hwsv-bundled -o result-hwsv`. Instead of starting `demo1`,
run this from the same folder:

```sh
./result-hwsv/bin/hwsv -basedir "$HOME/hexen2" -userdir "$PWD/hw-server" \
  -ip 127.0.0.1 -port 26951 +deathmatch 1 +coop 0 \
  +fraglimit 20 +timelimit 10 +map hwdm1
```

In **Hexenwail**, enter `connect hw://127.0.0.1:26951` in the console.
This example uses UDP **26951**, not the default 26950. For a
[LAN game](#lan-coop), change the address on both sides, keeping the port.
Testing two clients on one PC? If the second says `Address already in use`,
start that **client** with `-hwport 26902`. Both still join `:26951`.

In the **server terminal**, enter commands one at a time:

- `serverinfo` shows the map, `deathmatch 1`, `coop 0` and both limits.
  `status` lists players and frags.
- `map hwdm3` switches arenas immediately. Players reconnect automatically.
  Look for `HexenWorld signon complete: hwdm3` in the client.

The round ends at 20 frags for one player or 10 minutes from map load,
whichever comes first. Set either limit to `0` to disable it. If play
freezes at the limit, **wait five seconds, then press Attack** to advance.
The [built-in rotation](https://github.com/hexenwail/hexenwail/blob/0.8.1.6/gamecode/hc/hw/dmlevels.hc#L100-L119)
runs `hwdm1` through `hwdm5`, then `ravdm1` through `ravdm5` and back.

#### Choose your own map cycle {#map-cycle}

To alternate between `hwdm1` and `hwdm3` without a mod, enter these
lines in the **hwsv server terminal** before the round ends:

```
localinfo hwdm1 hwdm3
localinfo hwdm3 hwdm1
```

The first map on each line is the current arena, the second is next.
Type `localinfo` alone to check both rules. They don't interrupt play.
At the limit, `hwdm1` goes straight to `hwdm3`, then back to `hwdm1`
after the next round. Even if you switch immediately with `map hwdm3`,
the next round still starts on `hwdm1`.

To restore the built-in cycle, clear both rules with empty quotes:

```
localinfo hwdm1 ""
localinfo hwdm3 ""
```

Now a round on `hwdm1` leads to `hwdm2` again.

### Let other players join {#lan-coop}

`127.0.0.1` only works on the host itself. To play on your LAN, restart
the server with the host's LAN address after `-ip` instead. Give players
that same address to replace `127.0.0.1` in the client command. Allow the
matching **UDP** port through the host's firewall for your private network.
You don't need router port forwarding for players on the same LAN.

For a Windows Hexen II server, the source also provides `nix build .#h2ded-win64`.

## Finding a game

Check the [public server directory](/community/servers/) or arrange a game on the
[Hexen II Discord](/community/). There is no internet server browser in the client.
