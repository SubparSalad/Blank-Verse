# Blank Verse

Private project repository for Blank Verse: a PS1-style action JRPG, in the spirit of late-1990s Japanese RPGs. It holds the game's text, code, design notes and the Python and shell tools used to build and check it.

## What is here

- `game/PROGRESS.md`: where the build stands, what is done and what is next.
- `game/docs/`: chapter scripts and design notes.
- `game/src/`: Godot game code, scenes and tools (world generation, room checks, build and check scripts).
- `game/setup/`: scripts for compiling the Godot engine from source.
- `game/guides/`: player guides and the source for their site.
- `game/browser-draft/`: an early browser prototype (text and code only).
- `art-direction/`: art rules, status notes, sprite sheet metadata and the Python and shell tools that draw and check sprites.
- `design-mocks/`, `docs/`, `battle-prototype/`, `music-review/`: design mocks, notes, a battle prototype and music review notes (text only).

## What is not here

- Images, audio, video and fonts (PNG, WebP, OGG, MP3, MP4, TTF, WOFF2). There are about 27,000 image files. Large media stays out of git.
- The Godot engine binaries (`game/engine/`) and the packaged builds (`game/builds/`).
- The research folder: downloaded guides and reference-game material.
- Uploads and coordination notes.
- Python wheel files.

Because the art, audio and fonts are missing, the game will not run from this repository alone.

Scripts refer to files by paths relative to the repository root, so run them from there.
