---
title: "Two co-op starts, two rewards"
description: "Give each player a safe entrance and a barrel to smash. Check both players’ level-up messages on one machine."
weight: 80
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1 on Linux, bundled h2ded with two protocol 19 clients, retail Hexen II and ericw-tools 2.0.0-alpha11"
authors: ["Editor"]
entities: ["info_player_coop", "info_player_start", "obj_barrel", "light"]
tags: ["no-coding", "mapping-academy"]
---

A room that works in single player can kill the first player when a second one joins. Give each player a clear landing spot, then put a separate reward in front of each to check that both players can act independently.

## Lay out two lanes

Save [lvuptest.map](/modding/co-op-starts/lvuptest.map) and [room.wad](/modding/getting-set-up/room.wad) together. Or copy the [starter room](/modding/getting-set-up/), keeping the original `info_player_start` and light, and add these four points:

| Entity | Left origin | Right origin | Set on both |
| --- | --- | --- | --- |
| [info_player_coop](/reference/info_player_coop/) | `-64 -48 32` | `64 -48 32` | `angle` 90, `spawnflags` 1 |
| [obj_barrel](/reference/obj_barrel/) | `-64 0 8` | `64 0 8` | `health` 1, `experience_value` 2000 |

The starts are 128 units apart. Hexen II skips a co-op start if there's a player within 64 units. If it runs out of starts it can fall back to a single-player spot, so test with every slot occupied. **DEFAULT** (1) makes both starts available when loading the map directly. For a [hub entrance](/modding/hubs-and-puzzle-pieces/), give the group the `targetname` for that entrance instead.

Both players face north, with a barrel 48 units ahead. Each barrel breaks in one hit. The large reward is for testing, not a suggested balance for a campaign. It's a base value: a Paladin’s actual gain varies with Wisdom and level.

## Run two players locally

Compile in the folder with the map and WAD:

```sh
qbsp -hexen2 lvuptest.map
vis lvuptest.bsp
light -extra4 lvuptest.bsp
```

Copy `lvuptest.bsp` to `data1/maps/`. These Linux commands assume `h2ded` and `hexenwail` are on your path. See [dedicated servers](/play/multiplayer/#dedicated-servers) for the bundled server. In Bash, set `game` to the absolute path of the directory **containing** `data1` and run:

```sh
game="$HOME/hexen2"
lab=$(mktemp -d)
mkdir -p "$lab"/{server,left,right}/data1
h2ded -basedir "$game" -userdir "$lab/server" -dedicated 2 -noportals \
  -ip 127.0.0.1 -port 29131 -protocol 19 +deathmatch 0 +coop 1 \
  +jsp_levelup 1 +map lvuptest </dev/null &
server=$!
```

Once the server has loaded the map, run both clients in that **same Bash shell**. Separate user directories keep settings and logs apart. Each client binds its own loopback address.

```sh
hexenwail -basedir "$game" -userdir "$lab/left" -noportals -window \
  -ip 127.0.0.2 +name Left +playerclass 1 +connect 127.0.0.1:29131 &
hexenwail -basedir "$game" -userdir "$lab/right" -noportals -window \
  -ip 127.0.0.3 +name Right +playerclass 1 +connect 127.0.0.1:29131 &
```

Wait until both players are in the room. Without walking, swing at the barrel in each window. Each Paladin should reach level 2 on breaking **their own** barrel. Watch out for rats!

## Compare the messages

With `jsp_levelup 1`, a client that supports the enhanced message gets a centered level-up with health and mana gains, plus one line in the console. A client that doesn't advertise that support gets the ordinary “You are now level 2!” and “Paladin gained a level” lines, even on the same server.

Quit both clients and run `kill "$server"` in the original shell to stop your test server. For a control run, start again with `+jsp_levelup 0` on the server. Both players should still reach level 2, but both should now get the ordinary lines.
