---
title: "Music from your CDs"
description: "Rip the Hexen II and Portal of Praevus CDs, name the files, put them in the right folder, and fix the wrong music playing."
weight: 35
updated: "2026-12-16"
verified: "2026-12-16"
verifiedAgainst: "Hexenwail 0.8.1 source (bgmusic.c, cl_parse.c, menu.c, cmd.c, snd_dma.c) and the retail maps in pak0.pak, pak1.pak and pak3.pak"
---

Hexen II and Portal of Praevus carry their music twice: as MIDI files inside the game's pak
files, and as audio tracks on the game CDs. They are the same songs. Hexenwail plays the MIDI
with no setup (see [audio setup](/play/configuration/#audio-read-this-first); a new Hexen II
install starts with *Music Volume* at zero), and plays your CD rips instead whenever it
finds them, under the right names, in the right folder.

Everything below was checked against Hexenwail's source and the retail maps. The engine's
own copy of this page is
[`docs/README.music`](https://github.com/hexenwail/hexenwail/blob/master/docs/README.music).

## Quick start (Windows)

1. **Rip the audio tracks** from each CD with any ripper. Save them as Ogg Vorbis, Opus,
   MP3, FLAC or WAV; Ogg or Opus keep them small. The browser version only decodes MP3 and
   WAV (see [formats](#supported-formats)). The first track on both CDs is data, so the music
   starts at track 2: there is no `track01`.
2. **Rename each file** from its track number to the song name in the
   [tables below](#what-to-name-the-files): `track02.ogg` becomes `casa1.ogg`, and so on.
   The renaming is required. Hexen II maps ask for a song by name.
3. **Put them in a `music` folder** inside the game folder they belong to:

   | CD | Folder |
   |---|---|
   | Hexen II | `data1\music\` |
   | Portal of Praevus | `portals\music\` |

4. **Check Options → Sound.** *Music Type* should read **ALL CODECS** and *Music Volume*
   should be above zero.

{{< warn >}}
The Portal of Praevus rips go in `portals\music`, not `data1\music`. With them in `data1`,
Portal of Praevus plays Hexen II music or the original MIDI instead. See
[troubleshooting](#portal-of-praevus-plays-hexen-ii-music).
{{< /warn >}}

## Where the files go

```
Hexen II/                    ← the folder hexenwail.exe is started from
├── hexenwail.exe
├── data1/
│   ├── pak0.pak
│   ├── pak1.pak
│   └── music/               ← Hexen II rips: casa1.ogg … casb3.ogg
│       ├── casa1.ogg
│       └── …
└── portals/
    ├── pak3.pak
    └── music/               ← Portal of Praevus rips: tulku1.ogg … tulku10.ogg
        ├── tulku1.ogg
        └── …
```

**Windows.** Everything lives in the game folder: the one that holds `data1`, normally also
the one with `hexenwail.exe`. There is no separate user folder on Windows. Hexenwail takes
the game folder from the folder it is started in, so a shortcut must start in the game
folder; the `path` console command shows the folders it is using. For a game in
`C:\Games\Hexen2`:

```
C:\Games\Hexen2\data1\music\casa1.ogg
C:\Games\Hexen2\portals\music\tulku1.ogg
```

**Linux.** The `music` folders can go in the game folder or in your
[user directory](/play/installing-mods/#where-your-saves-go), which the engine prints to the
terminal at startup as `userdir is: …`: `~/.hexen2/` if you already have one, otherwise
`~/.local/share/hexen2/` (strictly, `$XDG_DATA_HOME/hexen2/`). Both places count the same,
so either works:

```
~/.local/share/hexen2/data1/music/casa1.ogg
~/.local/share/hexen2/portals/music/tulku1.ogg
```

**macOS.** Hexenwail has no released macOS build; the engine only builds for macOS in CI
(see [Pick an engine](/play/engines/#macos)). A build of your own uses
`~/Library/Application Support/Hexen2/` as its user folder, otherwise as Linux.

A few more places work:

- **A subfolder** one level down, such as `data1\music\cd-rips\casa1.ogg`, if it is a real
  folder on disk. Up to eight subfolder names are scanned.
- **Inside a pak or pk3 file**, as `music/casa1.ogg` in the archive.
- **A mod's own `music` folder**, which beats `portals` and `data1`. That is how a mod
  replaces a song.

When Portal of Praevus is running (started with `-portals`, or picked from **Mods**), the
engine searches both `data1` and `portals`, and `portals` wins when both have a file of the
same name. Hexen II on its own never looks in `portals`.

## What to name the files

The extension is whatever you ripped to (`.ogg`, `.opus`, `.mp3`, `.flac` or `.wav`); only
the name before it matters.

### Hexen II (original retail CD), into `data1\music`

| Track | Name | Track | Name | Track | Name |
|---|---|---|---|---|---|
| track02 | casa1 | track08 | egyp3 | track14 | roma3 |
| track03 | casa2 | track09 | meso1 | track15 | casb1 |
| track04 | casa3 | track10 | meso2 | track16 | casb2 |
| track05 | casa4 | track11 | meso3 | track17 | casb3 |
| track06 | egyp1 | track12 | roma1 | | |
| track07 | egyp2 | track13 | roma2 | | |

### Portal of Praevus, into `portals\music`

| Track | Name | Track | Name | Track | Name |
|---|---|---|---|---|---|
| track02 | tulku7 | track06 | tulku9 | track09 | tulku5 |
| track03 | tulku1 | track07 | tulku10 | track10 | tulku8 |
| track04 | tulku4 | track08 | tulku6 | track11 | tulku3 |
| track05 | tulku2 | | | | |

Track 12 on the Portal of Praevus CD is not used by any map; leave it out.

Portal of Praevus also uses five Hexen II songs, on its deathmatch maps `keep1` to `keep5`:
casa1 to casa4 and casb1. Those come from `data1\music`, so rip the Hexen II CD as well.

Both tables match the engine's rip scripts (below) and were spot-checked against the
retail maps, each of which names its song and its CD track. Every pair above agrees with the
maps, with three exceptions:

- No map uses CD track 15, so `track15` → `casb1` rests on the rip script alone. Rip it
  anyway: Portal of Praevus' keep5 plays casb1.
- `tower.bsp` (Hexen II) names the song casb2 but asks for CD track 3, which is casa2.
- `keep1` to `keep4` (Portal of Praevus) name casa1 to casa4 with CD tracks 2 to 5, and
  `keep5` names casb1 with CD track 6. Those are Hexen II's track numbers; on the Portal of
  Praevus disc, tracks 2 to 6 are tulku7, tulku1, tulku4, tulku2 and tulku9.

Each of these maps plays a different song under CD ONLY than under ALL CODECS.

### Other Hexen II discs

**Xplosiv budget re-release.** The tracks are in the reverse order of the original:

| Track | Name | Track | Name | Track | Name |
|---|---|---|---|---|---|
| track02 | casb3 | track08 | meso3 | track14 | casa4 |
| track03 | casb2 | track09 | meso2 | track15 | casa3 |
| track04 | casb1 | track10 | meso1 | track16 | casa2 |
| track05 | roma3 | track11 | egyp3 | track17 | casa1 |
| track06 | roma2 | track12 | egyp2 | | |
| track07 | roma1 | track13 | egyp1 | | |

**Matrox m3D bundle** ("Continent of Blackmarsh"). Four tracks, with 2 and 4 swapped:

| Track | Name | Track | Name |
|---|---|---|---|
| track02 | casa3 | track04 | casa1 |
| track03 | casa2 | track05 | casa4 |

### Rip scripts for Linux

The engine's source tree has scripts that rip a disc with `cdparanoia`, encode it with
`oggenc` and name the files from these tables:
[`scripts/cdrip_hexen2.sh`](https://github.com/hexenwail/hexenwail/blob/master/scripts/cdrip_hexen2.sh),
[`cdrip_hexen2_xplosiv.sh`](https://github.com/hexenwail/hexenwail/blob/master/scripts/cdrip_hexen2_xplosiv.sh),
[`cdrip_hexen2_matroxm3d.sh`](https://github.com/hexenwail/hexenwail/blob/master/scripts/cdrip_hexen2_matroxm3d.sh)
and
[`cdrip_missionpack.sh`](https://github.com/hexenwail/hexenwail/blob/master/scripts/cdrip_missionpack.sh)
(Portal of Praevus). Each writes `data1/music` or `portals/music` under the folder you run
it in; move the results into place afterwards.

## Music Type: what each setting plays

**Options → Sound → Music Type** has four settings:

| Setting | Console | Plays |
|---|---|---|
| **ALL CODECS** (default) | `bgmtype midi`, `bgm_extmusic 1` | your rip named after the song, else the original MIDI, else a rip named `trackNN` |
| **MIDI ONLY** | `bgmtype midi`, `bgm_extmusic 0` | the original MIDI only |
| **CD ONLY** | `bgmtype cd`, `bgm_extmusic 1` | a CD track, then a rip named `trackNN`, then the song as ALL CODECS finds it |
| **None** | `bgmtype none` | nothing |

Every map gives the client a song name (`casa1`, `tulku3`, …) and a CD track number. ALL
CODECS and MIDI ONLY try the name first; CD ONLY tries the number first. Whichever comes
first, the other is the fallback when nothing is found for it, so a mod that ships only
song-named files (Storm Over Thyrion) or only `trackNN` rips plays under both.

**ALL CODECS.** For a map whose song is `casa1`, the engine looks in every loaded game
folder for `music/casa1` as `.ogg`, `.opus`, `.mp3`, `.flac`, `.wav`, `.it`, `.s3m`, `.xm`,
`.mod` or `.umx` (also in `music/<subfolder>/`), and for the original `midi/casa1.mid`. The
highest priority folder wins: a mod over `portals`, `portals` over `data1`. Within one
folder the formats are tried in that order, so a rip beats the MIDI in the same folder's
pak. With no rip anywhere, the original MIDI plays. If there is no file by the song's name
at all, it falls back to the map's CD track: a `bgm_remap` for it, or a `trackNN` rip found
as CD ONLY finds it below. It never spins a real disc.

**CD ONLY.** For a map on CD track 3, the engine first tries a real audio CD. Linux and BSD
builds can play one; the Windows and browser builds cannot, so there it always moves on. It then looks for
`music/track03` as `.ogg`, `.opus`, `.mp3`, `.flac` or `.wav`, with the same folder
priority. If no track plays, it falls back to the song name, looked up as ALL CODECS does,
so your song-named rips still play for a map with no `trackNN` file. A disc that is already
playing the track a new map asks for keeps playing, so a hub's level changes and loading a
save don't restart it. Three catches:

- A `trackNN` file always wins when it exists, even when it belongs to the other game (next
  point).
- The `trackNN` step needs `bgm_extmusic 1`, which choosing CD ONLY in the menu sets. With it
  at 0 from the console or a config file, the step is skipped and only the MIDI can play.
- With Portal of Praevus running, any map asking for track 3 gets `portals\music\track03`,
  a Portal of Praevus song, even on Hexen II's own maps. And when `portals\music` has no
  `track03`, a Portal of Praevus map gets Hexen II's `data1\music\track03` instead.

ALL CODECS has none of these problems, which is why it is the default.

{{< note >}}
**Upgrading from an older build?** Up to 0.8.0-beta.r36 a new install started on CD ONLY,
because Raven's `default.cfg` inside `pak0.pak` and `pak3.pak` says `bgmtype cd`, and every
`config.cfg` saved since then copied it. Later builds start on ALL CODECS, after Raven's own
`default.cfg` only: a mod that ships its own `default.cfg` keeps the Music Type it sets. From
0.8.1, the first time a `config.cfg` saved by 0.8.0-beta.r37 or earlier is read, a CD ONLY in
it is switched to ALL CODECS once, with a line in the console saying so. Nothing in the old
file tells a deliberate CD ONLY from the copied default, so if you did want CD ONLY, pick it
again in the menu once; it is kept from then on.
{{< /note >}}

**A loose `default.cfg` replaces Raven's.** Hexen II reads a game folder's loose files before
its pak files, so a `default.cfg` sitting directly in `data1` or `portals` (some repacks
ship one) is the one that runs, and its Music Type is kept, CD ONLY included. Set *Music
Type* once in the menu, or delete that file or fix its `bgmtype` line.

**Options → Reset to Defaults** runs `default.cfg` again. After Raven's own file that sets
*Music Type* to ALL CODECS, and it also puts *Music Volume* back to Raven's value: 0 for
Hexen II, 1 for Portal of Praevus.

## Supported formats

| Format | Extension | ALL CODECS | CD ONLY (`trackNN`) |
|---|---|---|---|
| Ogg Vorbis | `.ogg` | yes | yes |
| Opus | `.opus` | yes | yes |
| MP3 | `.mp3` | yes | yes |
| FLAC | `.flac` | yes | yes |
| WAV | `.wav` | yes | yes |
| Tracker | `.it` `.s3m` `.xm` `.mod` | yes | no |
| Unreal music | `.umx` | yes | no |
| MIDI | `.mid`, in `midi/` | yes | no |

The Windows and Linux releases have every format. The browser version is built without
Ogg Vorbis, Opus, FLAC and tracker support, so it plays MP3 and WAV rips only (and the
original MIDI). The engine lists what it can play at startup:

```
BGM: MIDI driver: midiStream for Windows
BGM: stream codecs: ogg opus mp3 flac wav it s3m xm mod umx
```

## Console commands

Open the console with the `~` key.

| Command | Does |
|---|---|
| `music casa1` | Plays a song now, trying `.ogg`, `.opus`, `.mp3`, `.flac`, `.wav`, `.it`, `.s3m`, `.xm`, `.mod`, `.umx`, then the MIDI. Ignores *Music Type*, so it is the quickest way to test a file. |
| `music casa1.flac` | Plays only that format. |
| `music_stop`, `music_pause`, `music_resume` | What they say. |
| `music_loop 0` / `1` | Play once, or loop (the default). |
| `music_jump <order>` | Jump to a pattern order, tracker music only. |
| `bgm_remap 3 casa2` | Under CD ONLY, play the song `casa2` whenever a map asks for track 3. It finds the song as ALL CODECS does, so with `bgm_extmusic 0` it skips your rips and plays the MIDI: set `bgm_extmusic 1` with it. `bgm_remap list` shows the remaps, `bgm_remap 3 -` removes one, `bgm_remap reset` removes all. Remaps are not saved: put them in `autoexec.cfg`, a separate one in `data1` and `portals`, since the two games number their tracks differently. |
| `bgmvolume 0.7` | Music volume, 0 to 1. |

`-noextmusic` on the command line keeps map music off your rips (the `music` command still
plays them).

## Troubleshooting

Type `developer 1` in the console for the extra `BGM:` lines, and `condump` to save the
console to `condump.txt` for a bug report.

### Portal of Praevus plays Hexen II music

The Portal of Praevus rips are not where the engine looks, or *Music Type* is CD ONLY.

- **They are in `data1\music`.** Move them to `portals\music`.
- **Music Type is CD ONLY.** A Portal of Praevus map asking for track 3 finds no
  `portals\music\track03`, so it plays Hexen II's `data1\music\track03`. Switch to ALL
  CODECS and rename the Portal of Praevus files to `tulku1` … `tulku10`. A fresh install can
  start on CD ONLY when `portals` holds a loose `default.cfg` that says so (see
  [above](#music-type-what-each-setting-plays)).
- **On ALL CODECS, rips named `tulku1` but stored in `data1\music`** lose to the original
  MIDI inside `portals\pak3.pak`, so you hear MIDI. Move them to `portals\music`.

### My rips are ignored and I hear the MIDI

- *Music Type* is MIDI ONLY, `bgm_extmusic` is 0, or the game was started with
  `-noextmusic`.
- The files are still named `track02` and so on. ALL CODECS wants song names.
- The rip is in a lower priority folder than the MIDI (see above).
- The format is missing from the `BGM: stream codecs` line.

Type `music casa1` (or whichever song) in the console. If that plays your rip, the file is
fine and the cause is one of the settings above.

### No music at all

- **Music Volume is 0.** Raven's Hexen II `default.cfg` sets `bgmvolume 0`, so a new Hexen
  II install starts muted. Raise *Music Volume* in **Options → Sound**.
- *Music Type* is None.
- `BGM: MIDI driver: none (midi-named music will not play)` at startup: no MIDI synth, so
  only rips can play.
- `BGM: no music for this map (MIDI "casa1", CD track 3, Music Type …)` when a map starts:
  neither the song nor the track was found, under the Music Type it names. There is no file
  by the song's name in any `music` or `midi` folder, and no `track03` rip (or, on CD ONLY,
  no disc playing it). With *Music Type* MIDI ONLY, or `bgm_extmusic 0`, your rips are not
  looked at: pick ALL CODECS in the menu, which sets both.
- To see which file failed and why, play it by hand in the console: `music casa1` for a
  song-named rip, `music track03` for a track rip. A typed `music` always reports a miss,
  such as `Couldn't handle music file …` for a file that is damaged or not really that
  format.

### Which folders does it search?

Type `path` in the console. It lists every folder and pak being searched, highest priority
first.
