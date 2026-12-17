---
title: "Multiplayer"
description: "Hexen II's own multiplayer and HexenWorld: how to host, how to join, and what each needs."
weight: 55
updated: "2026-12-17"
verified: "2026-12-11"
---

Hexen II has two kinds of multiplayer, and they do not mix: a server of one kind cannot take
players of the other.

| | Hexen II multiplayer | HexenWorld |
|---|---|---|
| What it is | the game's own deathmatch and co-op, as shipped | Raven's later QuakeWorld-style fork, built for play over the internet |
| Extra data | none | `hw/pak4.pak`, free (see below) |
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

HexenWorld needs one extra file, `hw/pak4.pak`. It is free, but on no retail disc: Raven
released it as a beta add-on. The uHexen2 project hosts it:
[hexenworld-pakfiles](https://sourceforge.net/projects/uhexen2/files/Hexen2%20GameData/hexenworld-pakfiles/).
Extract it so that `pak4.pak` ends up in an `hw/` folder beside `data1/`.

**Join** from **Multiplayer → Join a Game → HexenWorld**, which remembers the servers you
have used and asks for a new address, or in the console:

```
connect hw://192.0.2.10:26950
```

The [HexenWorld client](https://github.com/hexenwail/hexenwail/blob/master/engine/hexenworld/README.md)
is built into Hexenwail. You don't need a second executable. Don't use FTEQW
to join these servers: [FTE's own guide](https://fte.triptohell.info/readme#hexen2)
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

## Dedicated servers

For a server that runs without anyone playing on it, Hexenwail provides `h2ded` (Hexen II)
and `hwsv` (HexenWorld). Both need the retail `data1`; `hwsv` also needs `hw/pak4.pak` and
HexenWorld's game code, `hw/hwprogs.dat`, which is not inside `pak4.pak`.
Build the server with its game code included and it needs nothing more. They
are built from the [source repository](https://github.com/hexenwail/hexenwail) with Nix
(`nix build .#h2ded-bundled`, `nix build .#hwsv-bundled`; `.#h2ded-win64` builds `h2ded`
for Windows), and are not in the release downloads. Joining a HexenWorld server needs only
`pak4.pak`: the game code runs on the server.

## Finding a game

Check the [public server directory](/community/servers/) or arrange a game on the
[Hexen II Discord](/community/). There is no internet server browser in the client.
