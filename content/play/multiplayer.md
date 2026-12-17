---
title: "Multiplayer"
description: "Hexen II's own multiplayer and HexenWorld: how to host, how to join, and what each needs."
weight: 55
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Local join: Hexenwail 0.8.1.3 Linux ZIP and hwsv 0.8.1.3. Mods: collection and standalone checksums, files, guides and bindings, not live matches"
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

## Hexen II multiplayer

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
| Windows x86-64 | [Base ZIP](/files/#uhexen2) **and** [HexenWorld ZIP](/files/#uhexen2-hw) | `glhwcl.exe` or `hwcl.exe` |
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

- [HexArena](/maps/hexarena/#install-and-join) (`ha2.zip`): join the duel queue.
- [DungeonBreak](/maps/dungeonbreak/#install-and-join) (`dungeonbreak.tgz`): pick a side and free prisoners.
- [HexenWorld CTF](/maps/hexenworld-ctf/#install-and-join) (`hwctf.tgz`): join a team and capture the flag.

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

For a server that runs without anyone playing on it, Hexenwail provides `h2ded` (Hexen II)
and `hwsv` (HexenWorld). Both need the retail `data1`; `hwsv` also needs `hw/pak4.pak` and
HexenWorld's game code, `hw/hwprogs.dat`, which is not inside `pak4.pak`.
Build the server with its game code included and it needs nothing more. They
are built from the [source repository](https://github.com/hexenwail/hexenwail) with Nix
(`nix build .#h2ded-bundled`, `nix build .#hwsv-bundled`; `.#h2ded-win64` builds `h2ded`
for Windows), and are not in the release downloads. Players joining a server
don't need to install `hwprogs.dat` separately.

## Finding a game

Check the [public server directory](/community/servers/) or arrange a game on the
[Hexen II Discord](/community/). There is no internet server browser in the client.
