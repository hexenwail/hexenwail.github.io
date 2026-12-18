---
title: "Music from your CDs"
description: "Set up named CD rips, numbered music packs and startup music, or find out why Hexenwail picked the wrong song."
weight: 35
updated: "2026-12-18"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.4 Linux ZIP with Portal of Praevus: startup MP3, numbered Ogg tracks on tower and tibet4, named fallback and FluidSynth MIDI."
---

Hexen II and Portal of Praevus include the same songs as MIDI in the game files and as
audio tracks on the CDs. For MIDI, see [audio setup](/play/configuration/#audio-read-this-first).
For your own CD rips, use **ALL CODECS** and name the songs as below. Already have
`hexen2` and `portal` folders full of numbered tracks? [Use MUSIC PACK](#music-pack)
without renaming them.

This guide follows the [0.8.1.4 music instructions](https://github.com/hexenwail/hexenwail/blob/0.8.1.4/docs/README.music)
and [track selection code](https://github.com/hexenwail/hexenwail/blob/0.8.1.4/engine/h2shared/bgmusic.c).

## Quick start (Windows)

1. **Rip the audio tracks** from each CD with any ripper. Save them as Ogg Vorbis, Opus,
   MP3, FLAC or WAV; Ogg or Opus keep them small. The browser version only decodes MP3 and
   WAV (see [formats](#supported-formats)). The first track on both CDs is data, so the music
   starts at track 2: there is no `track01`.
2. **Rename each file** from its track number to the song name in the
   [tables below](#what-to-name-the-files): `track02.ogg` becomes `casa1.ogg`, and so on.
   On ALL CODECS the original MIDI normally plays before a file still named `track02`.
3. **Put them in a `music` folder** inside the game folder they belong to:

   | CD | Folder |
   |---|---|
   | Hexen II | `data1\music\` |
   | Portal of Praevus | `portals\music\` |

4. **Check Options → Sound.** Set *Music Type* to **ALL CODECS** and raise *Music Volume*.
   For the expansion, select **Portal of Praevus** in **Mods** or start with `-portals`.

{{< warn >}}
Song-named Portal of Praevus rips go in `portals\music`, not `data1\music`. In `data1`
they lose to the expansion's original MIDI. See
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
the game folder from the shortcut's *Start in* folder unless `-basedir` overrides it.
The `path` console command shows the folders it is using. For a game in
`C:\Games\Hexen2`:

```
C:\Games\Hexen2\data1\music\casa1.ogg
C:\Games\Hexen2\portals\music\tulku1.ogg
```

**Linux.** The `music` folders can go in the game folder or in your
[user directory](/play/installing-mods/#where-your-saves-go), which the engine prints to the
terminal at startup as `userdir is: …`: `~/.hexen2/` if you already have one, otherwise
`~/.local/share/hexen2/` (strictly, `$XDG_DATA_HOME/hexen2/`). `-userdir` overrides these
defaults. The user copy wins if the same file is in both places. For example:

```
~/.local/share/hexen2/data1/music/casa1.ogg
~/.local/share/hexen2/portals/music/tulku1.ogg
```

**Flatpak.** Use `~/.var/app/io.github.hexenwail.hexenwail/.hexen2/` as the parent of
`data1/` and `portals/`.

**Browser.** Import a ZIP that keeps the folders intact, for example
`data1/music/casa1.mp3` and `portals/music/tulku1.mp3`. A top-level `music/` folder
goes into `data1`, even for expansion songs.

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

[Look up your level](/raven-maps/) and choose the `.bsp` link for its
song name and track number. The two can point to different songs.
Add the extension you ripped to (`.ogg`, `.opus`, `.mp3`, `.flac` or `.wav`).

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

The [first five levels of Portal of Praevus](/raven-maps/#keep) use five
Hexen II songs: `casa1` to `casa4` and `casb1`. Those come from
`data1\music`, so rip the Hexen II CD as well.

The tables follow the rip scripts below. Some maps ask for a different song by number
than by name:

- No map uses CD track 15, so `track15` → `casb1` rests on the rip script alone. Rip it
  anyway: Portal of Praevus' keep5 plays casb1.
- `tower.bsp` (Hexen II) names the song casb2 but asks for CD track 3, which is casa2.
- `keep1` to `keep4` (Portal of Praevus) pair casa1 to casa4 with tracks 2 to 5. Those
  tracks match on the Hexen II CD, but play tulku7, tulku1, tulku4 and tulku2 on the
  expansion CD.
- `keep5` asks for casb1 but specifies track 6: egyp1 on the original CD and tulku9 on
  the expansion CD.

That difference matters with a disc or numbered rip, including MUSIC PACK.
If playback falls back to the song name, you hear the same song as on ALL CODECS.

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
[`scripts/cdrip_hexen2.sh`](https://github.com/hexenwail/hexenwail/blob/0.8.1.4/scripts/cdrip_hexen2.sh),
[`cdrip_hexen2_xplosiv.sh`](https://github.com/hexenwail/hexenwail/blob/0.8.1.4/scripts/cdrip_hexen2_xplosiv.sh),
[`cdrip_hexen2_matroxm3d.sh`](https://github.com/hexenwail/hexenwail/blob/0.8.1.4/scripts/cdrip_hexen2_matroxm3d.sh)
and
[`cdrip_missionpack.sh`](https://github.com/hexenwail/hexenwail/blob/0.8.1.4/scripts/cdrip_missionpack.sh)
(Portal of Praevus). Each writes `data1/music` or `portals/music` under the folder you run
it in; move the results into place afterwards.

## Music Type: what each setting plays

**Options → Sound → Music Type** sets both console variables. Without custom track remaps:

| Setting | Console | Plays |
|---|---|---|
| **ALL CODECS** (default) | `bgmtype midi`, `bgm_extmusic 1` | the song by name (rip or MIDI), then a `trackNN` rip if the song fails |
| **MIDI ONLY** | `bgmtype midi`, `bgm_extmusic 0` | the original MIDI only |
| **CD ONLY** | `bgmtype cd`, `bgm_extmusic 1` | a CD track, then a rip named `trackNN`, then the song as ALL CODECS finds it |
| **MUSIC PACK** | `bgmtype mp3`, `bgm_extmusic 1` | the campaign's numbered Ogg or MP3, then the song by name; never a disc |
| **None** | `bgmtype none`, `bgm_extmusic 1` | no map or startup music |

Most maps specify both a song name (`casa1`, `tulku3`, …) and a CD track number.
If a map gives just one, the engine tries that one. MIDI ONLY never searches for
`trackNN` rips. A map with neither has no music.

**ALL CODECS.** For a map whose song is `casa1`, the engine looks in every loaded game
folder for `music/casa1` as `.ogg`, `.opus`, `.mp3`, `.flac`, `.wav`, `.it`, `.s3m`, `.xm`,
`.mod` or `.umx` (also in `music/<subfolder>/`), and for the original `midi/casa1.mid`. The
highest priority folder wins: a mod over `portals`, `portals` over `data1`. Within one
folder the formats are tried in that order, so a rip beats the MIDI in the same folder's
pak. If the selected file fails to play or no song is found, the engine tries the
map's CD track number. It never spins a real disc.

**CD ONLY.** For a map on CD track 3, without a [remap](#console-commands), the engine
first tries a real audio CD. Linux and BSD builds can play one; the Windows and browser
builds cannot, so there it always moves on. It then looks for
`music/track03` as `.ogg`, `.opus`, `.mp3`, `.flac` or `.wav`, with the same folder
priority. If no track plays, it falls back to the song name, looked up as ALL CODECS does,
so your song-named rips still play for a map with no `trackNN` file. A disc that is already
playing the track a new map asks for keeps playing, so a hub's level changes and loading a
save don't restart it.

**Track numbers overlap.** With Portal of Praevus running, `portals\music\track03`
beats `data1\music\track03`, even on Hexen II maps. If only `data1\music\track03` exists,
an expansion map can play Hexen II music instead. Use song names or a separate
subfolder for each campaign.

### Music Pack

Keep the numbers, including the leading zero. Both sets can live under `data1`.
For example, two different songs are track 03:

Hexen II (`casa2`):  
`data1/music/hexen2/track03.ogg`

Portal of Praevus (`tulku1`):  
`data1/music/portal/track03.ogg`

Choose **MUSIC PACK**. The **map's folder** decides which set plays, even in demos
and on remote servers. Maps from `portals` use `music/portal/` (singular).
Maps from `data1` or a mod use `music/hexen2/`, even with the expansion active.
These exact paths also work inside a pak or pk3, starting at `music/`.

To check both sets, **save your game first**. With Portal of Praevus running,
type `developer 1` in the console, then `map tower`. Look for
`BGM: playing music/hexen2/track03.ogg`. Now try `map tibet4`. The line
should switch to `music/portal/track03.ogg`.

Only `.ogg` (Vorbis) and `.mp3` count as pack tracks. Use MP3 in the browser.
A mod's MP3 beats a base game's Ogg; within one game folder Ogg comes first.
If neither plays, the map's song name is next, **not** a shared `music/track03` file.
CD ONLY and ALL CODECS also skip the other campaign's subfolder on numbered lookups,
but still accept shared files. For the same folder and format they check the shared
file first, then the matching campaign, then other loose subfolders.

### Startup music

Add `data1/music/menu.ogg` or `data1/music/menu.mp3` to loop a song when launching
without a game or demo. The same format and folder priorities as MUSIC PACK apply.
ALL CODECS and CD ONLY work too. A saved *Music Volume* of zero, MIDI ONLY, None,
`bgm_extmusic 0` or `-noextmusic` skips it. Starting a game or demo stops it;
pressing **Esc** won't restart it. Type `music menu` to play it manually.

### Defaults and upgrades

Hexen II and Portal of Praevus share `data1/config.cfg`; mods have their own.
Hexenwail selects ALL CODECS after Raven's original `default.cfg`. A modified
`default.cfg` can select CD ONLY instead. Your `config.cfg` and `autoexec.cfg`
run afterwards. CD ONLY in a pre-0.8.1 `config.cfg` switches to ALL CODECS once;
if you meant to use CD ONLY, select it again.

**Options → Reset to Defaults** runs `default.cfg` again. After Raven's own file that sets
*Music Type* to ALL CODECS, and it also puts *Music Volume* back to Raven's value: 0 for
Hexen II, 1 for Portal of Praevus.

## Supported formats

The numbered column covers CD ONLY and the ALL CODECS fallback.
[Music packs](#music-pack) and [startup music](#startup-music) take only Ogg Vorbis or MP3.

| Format | Extension | Song name | Numbered rip (`trackNN`) |
|---|---|---|---|
| Ogg Vorbis | `.ogg` | yes | yes |
| Opus | `.opus` | yes | yes |
| MP3 | `.mp3` | yes | yes |
| FLAC | `.flac` | yes | yes |
| WAV | `.wav` | yes | yes |
| Tracker | `.it` `.s3m` `.xm` `.mod` | yes | no |
| Unreal music | `.umx` | yes | no |
| MIDI | `.mid`, in `midi/` | yes | no |

The Windows and Linux releases have every format in the table. The browser version is built without
Ogg Vorbis, Opus, FLAC and tracker support, so it plays MP3 and WAV rips only (and the
original MIDI). The engine lists what it can play at startup:

```
BGM: MIDI driver: midiStream for Windows
BGM: stream codecs: ogg opus mp3 flac wav it s3m xm mod umx
```

### My rips are M4A, AAC, AC-3 or WMA

Check `BGM: stream codecs` above. If your extension is missing, changing the filename
won't convert the audio. For example, to play track 2 from the original Hexen II CD
in the Windows or Linux release, run [FFmpeg](https://ffmpeg.org/download.html) in the
folder holding the rip:

```sh
ffmpeg -i "Track 02.m4a" -vn -ac 2 -c:a flac casa1.flac
```

Replace `Track 02.m4a` with your filename. Move `casa1.flac` to `data1/music/`,
then type `music casa1.flac` in the game console. Use **ALL CODECS** for automatic
playback. For other tracks, use the [name for your disc](#what-to-name-the-files).
FLAC avoids another lossy encode, but it can't restore quality lost in the first rip.

For **MUSIC PACK**, use MP3 instead. Put the result in `data1/music/hexen2/`:

```sh
ffmpeg -i "Track 02.m4a" -vn -ac 2 -c:a libmp3lame -q:a 2 track02.mp3
```

If you build from source, the [optional FFmpeg build](https://github.com/hexenwail/hexenwail/blob/master/docs/README.music)
plays AAC (`.m4a` or `.aac`), `.ac3` and `.wma` directly as named songs and numbered
rips. It doesn't change what MUSIC PACK or startup music accepts.

## Console commands

Open the console with the key below **Esc**. Unlike map playback, `music` tries formats
before comparing folders, doesn't scan subfolders and ignores Music Type and `bgm_extmusic`.

| Command | Does |
|---|---|
| `music casa1` | Try the available formats in order, including MIDI. `music casa1.mid` tests just the MIDI. |
| `music tulku1.ogg` | Tests `music/tulku1.ogg` without falling back to MIDI. Give any subfolder too: `music cd-rips/tulku1.ogg`. |
| `music portal/track03.ogg` | Test the expansion pack file directly, regardless of the current map. |
| `music_stop`, `music_pause`, `music_resume` | What they say. |
| `music_loop 0` / `1` | Play once, or loop (the default). |
| `music_jump <order>` | Jump to a pattern order, tracker music only. |
| `bgm_remap 3 casa2` | Replace track 3 with the song `casa2`. `bgm_remap list` shows remaps, `bgm_remap 3 -` removes one, `bgm_remap reset` removes all. |
| `bgmvolume 0.7` | Music Volume (0–1), including MIDI when linked. |
| `midi_volume 50` | Set MIDI alone to 50% (0–100); `midi_volume -1` links it to Music Volume again. |
| `mute` | Silence or restore effects and both music levels. |

A **remap** replaces the entire numbered lookup, even if the replacement fails. On CD
ONLY and MUSIC PACK it takes the place of any disc or numbered file, before the map's song name.
On ALL CODECS and MIDI ONLY it is tried only if the map's song is missing or fails.
Remaps are not saved. Put them in the appropriate game's `autoexec.cfg` since `data1`
and `portals` number their tracks differently.

With `bgm_extmusic 0` or `-noextmusic`, the game skips numbered files (including packs)
and looks up bare song names (including remaps) as MIDI only. This does not disable a physical CD. An
explicit filename such as `bgm_remap 3 tulku1.ogg` bypasses that restriction, as does
the `music` command.

## Troubleshooting

Type `developer 1` **before loading the map**. Look for `BGM: playing` and the filename,
or `BGM: couldn't decode` for a damaged or mislabeled file. `condump` saves the console
to `condump.txt` for a bug report.

### Portal of Praevus plays Hexen II music

On `keep1` to `keep5`, Hexen II songs are normal by name. Otherwise:

- Type `path` to check that `portals` and `pak3.pak` are loaded. If not, select the
  expansion in **Mods**. Check `bgm_remap list` for overrides from the other CD.
- **MUSIC PACK:** Check `data1/music/portal/track03.ogg` (not `music/portals/`).
  Test it with `music portal/track03.ogg`, substituting your track and extension.
- **CD ONLY:** If `portals\music\track03` is missing, an expansion map can play
  Hexen II's `data1\music\track03`. Switch to ALL CODECS and rename the expansion
  rips to `tulku1` … `tulku10`, or use [Music Pack](#music-pack).
- **On ALL CODECS, rips named `tulku1` but stored in `data1\music`** lose to the original
  MIDI inside `portals\pak3.pak`, so you hear MIDI. Move them to `portals\music`.

### My rips are ignored and I hear the MIDI

- *Music Type* is MIDI ONLY, `bgm_extmusic` is 0, or the game was started with
  `-noextmusic`.
- The files are still named `track02` and so on. ALL CODECS tries the song first.
  For a [music pack](#music-pack), select MUSIC PACK and check the campaign subfolder.
- The rip is in a lower priority folder than the MIDI (see above).
- The format is missing from the `BGM: stream codecs` line. [Convert the rip](#my-rips-are-m4a-aac-ac-3-or-wma)
  rather than changing its extension.

While playing, type `music casa1.ogg` or `music tulku1.ogg` in the console, using your
file's actual extension. If it plays, check the settings and folder priority above.

### No music at all

- Check [both volume settings](/play/configuration/#audio-read-this-first). A saved
  `bgmvolume 0` or `+bgmvolume 0` at launch silences rips and linked MIDI. An independent
  `midi_volume 0` silences MIDI even with Music Volume up.
- *Music Type* is None. If only the menu is silent, [startup music](#startup-music) is optional.
- `BGM: MIDI driver: none (midi-named music will not play)` at startup: no MIDI synth, so
  only rips can play.
- `BGM: stream codecs: none` means this build can't decode rips.
- `BGM: no music for this map (MIDI "casa1", CD track 2, Music Type …)` means neither
  source played. Check `bgm_remap list` and try the files directly, for example
  `music casa1.ogg` and `music track02.ogg`. `Couldn't handle music file …` can mean
  the file is missing, damaged or not really that format.

### Which folders does it search?

Type `path` in the console. It lists every folder and pak being searched, highest priority
first.
