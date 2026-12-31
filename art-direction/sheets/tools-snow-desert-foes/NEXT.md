# Snow and desert foes: done, not yet judged (31 December 2026)
All eight have a full sheet, transparent grid, frames, json, game-speed clip and NOTE.md (how it fights, effects needed), each in `../<key>/`.
Line-up and one reel of all eight clips: `../snow-desert-foes-lineup/`.

| Foe | Key | Script | Drawings |
|---|---|---|---|
| Curtain Ox | curtain-ox | ox.py | 32 |
| Snowgather | snowgather | snail.py | 33 |
| Eavesdrop | eavesdrop | bat.py | 30 |
| Steambather | steambather | bather.py | 28 |
| Noon Tortoise | noon-tortoise | tortoise.py | 32 |
| Hourglass Wasp | hourglass-wasp | wasp.py | 36 |
| Old Twoleaf | old-twoleaf | twoleaf.py | 29 |
| Springheel | springheel | springheel.py | 27 |

**Known weak spots**
- Snowgather, Old Twoleaf and Springheel are small at game size.
- The tortoise, ox, snail and twoleaf are seen a little from above, so near feet can sit up to about 14 pixels below the ground point (`sink` in main() lifts it). The check flags Snowgather twice (12 px) and the tortoise once.
- Curtain Ox's ice has faint level bands.

**Checked:** one web search per idea found no game creature with the same design. A light check, not a legal one. Diablo has a plain Sand Wasp and several games have ice bats, so the hourglass and the stolen roof are the whole point of those two.
**To rebuild:** put `tools-foes`, `tools-wild-foes` and this folder side by side, install numpy, scipy and pillow (ffmpeg for clips), then `python3 <script>.py` (full sheet, clip, check, in out/) or `python3 <script>.py x` (every drawing to /tmp). `python3 lineup.py` draws the line-up.
