# Blank Verse

Blank Verse is an original action role-playing game in development. It is in the spirit of late-1990s Japanese RPGs, with a modern widescreen finish, and it is built with Godot 4.8.

This repository is **public**. It holds the game's source, text and tools, and the notes about them. For the current build and what comes next, see [`game/PROGRESS.md`](game/PROGRESS.md).

Keep personal details out of this repository: no names, contact details, account data or local file paths.

## Layout

| Folder | What it holds |
| --- | --- |
| [`game/`](game/) | The game: progress notes, design and story text, the Godot project and its tools, player guides and engine build scripts. |
| [`art-direction/`](art-direction/) | Art rules and status, sprite-sheet data (JSON and notes), and the Python tools that draw sprites and portraits. |
| [`design-mocks/`](design-mocks/) | Early visual mocks in Python. Some are superseded by the 2D direction in `game/`. |
| [`battle-prototype/`](battle-prototype/) | An early single-file battle test. The game in `game/` replaces it. |
| [`docs/`](docs/) | Scripts that draw the example pictures for the "what to expect" document, and its notes. |
| [`music-review/`](music-review/) | The listening page for the 34 pieces of music, and the data it is built from. |

Many folders also hold `NOTE`, `NOTES`, `NEXT` and `HOWTO` files. They are working notes from the art and tools, and some are dated.

### Inside `game/`

- `PROGRESS.md`: what is done, what is not, and how to work on the game.
- `docs/`: design notes (`design.txt`), the story as readable chapter scripts and a draft scene. `old-scripts-2026-12-31/` keeps superseded drafts.
- `src/code/`: GDScript in a compact, one-line form. **Edit here.**
- `src/data/`: story, room, Aside and errand text. **Edit here.**
- `src/game/`: the Godot project. `src/game/src/` holds the expanded GDScript that `tools/gdx.py` makes from `src/code/`. Files in `src/game/data/` with the same names as files in `src/data/` are copies that `build.sh` refreshes, so edit the originals in `src/data/`.
- `src/tools/`: the Python and Godot tools that make the map, rooms, sprites, interface art and checks.
- `src/build.sh`, `src/run.sh`, `src/chk.sh`, `src/sim.sh`, `src/sims.sh`: build a release, run the game, compile-check it, and run battle simulations.
- `guides/`: the player documents (patch notes, change log and guides) and the script that builds their page.
- `setup/`: scripts that compile the Godot engine for the builds.
- `browser-draft/`: early browser files. The font data in them is read by the art and interface tools, so it stays.

## What is left out

- Images (PNG, WebP, JPG, GIF, PSD), audio (WAV, OGG, MP3), video (MP4, MOV, WebM) and fonts (TTF, OTF, WOFF2). Large media stays out of git.
- Godot engine binaries, packaged builds and the `out/` folder.
- Research: downloaded guides, transcripts and reference-game material.
- Uploads, coordination files, archives, Python wheels, caches, logs, local settings and secrets.

The [`.gitignore`](.gitignore) blocks these. The [`.gitattributes`](.gitattributes) file stores text with LF line endings.

## Running it

A clone has the code, text and tools, but not the art, audio, fonts or engine, so it cannot run the game on its own. The player guides and the music page refer to images and audio that are not here, so parts of those pages will be blank. `src/build.sh` runs from `src/` and expects a built Godot engine in `~/godotengine`; the scripts in `setup/` build it.

## License

No license has been chosen yet.
