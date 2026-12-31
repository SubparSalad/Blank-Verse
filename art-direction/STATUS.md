**31 December 2026, 08:55 UTC: art restarted for SKETCHES ONLY** ("Sketch out some Sprites", "And NPC's"). Four free sheets in `sketches/`, all from drawings we already had, no credits spent: Caz's 8 poses, six townspeople, Severine with the Crane, and heroes at 100% against 75%. New drawings (other heroes, foes, more townspeople) were offered on a decision card; the person chose "Don't spend any" at 09:01 UTC, so no credits. Animation and mass production stay stopped. Scripts: `src/sizetest.py`, `src/sketchsheet.py`, `src/sketchsheet2.py`.

# Blank Verse art: modern PS1-style look (31 December 2026)

LOOK APPROVED by the person on 31 December 2026 ("Yes, now show Caz moving"). The movement test in motion/ was REJECTED by the person on 31 December 2026 ("No, this doesn't work"). Do not use its frames in the game. No new art spending until they approve another method.

WORK STOPPED on 31 December 2026 at the person's request ("and then stop work"). Animation is undecided: no method is approved, and no credits may be spent. The still look stays approved. Resume only when the person says so.

NEXT MOVEMENT TEST, PLANNED ONLY: 8 run and 8 swing poses with timing on a plain figure, in pose-plan/PLAN.md. Not art, not approved, no credits spent. The drawings wait for the decision card about testing a fully redrawn Caz.

SECOND MOVEMENT TEST, REJECTED by the person on 31 December 2026 ("No, still not right", and "These animations look like a shitty mobile game."). Do not use it. Study and next method: research/how-ps1-sprites-moved.md. Files: motion2/caz_battle.mp4 (6 s, in the battle) and motion2/caz_closeup.mp4 (game speed, then quarter speed). No credits spent. Method: Caz is cut into overlapping parts from the approved drawings, bent at the joints by src/rig.py, posed by src/pose.py, and performed by src/move.py (run, hop-turn, two-hit axe attack, idle). Cape and hair are springs dragged by the body. 30 drawings a second, 5 and 9 tick pauses on the two hits. Rendered by src/battle2.py and src/closeup2.py; src/slide.py measures foot sliding and src/jumps.py measures sudden joint jumps. In the run, planted feet do not slide. Known limits: one facial expression, no body turn (he hops round), arms cross the face when the axe is overhead, Severine and the Crane only breathe.


Direction, their words: "Shoot for modern PS1 JRPG?" and "yes" to updating the project rules to match. Their verdict on the first proof set (proof-set/): "It just doesn't look polished like a proper game i've told you in references."

## Look at
- modern/battle.png and modern/town.png: the two finished screens, 1280x720
- modern/compare_battle.png and modern/compare_town.png: last proof set beside the new one

- motion/caz_battle.mp4 (run and axe chop in the battle), motion/caz_closeup.mp4 (game speed, then quarter speed), motion/caz_frames.png (all 16 drawings)
- motion/caz_sheet.png and .json: the same 16 drawings, transparent, lined up, with timings, for the engine

## Settings for the build
| Item | Value |
|---|---|
| Output | 1280x720, 16:9 |
| World layer (rooms and figures) | 640x360, enlarged 2x with square pixels, so rooms and figures share one pixel grid |
| Interface and portraits | drawn smooth at 1280x720 over the world |
| Battle figures | about 112 px tall in the 640x360 world, one sheet pixel to one world pixel |
| Large boss (the Crane) | about 244x255 px in the world |
| Town figures | about 65 to 95 px tall, smaller with distance |
| Dialogue portrait | about 370 px tall on screen; battle portrait about 165 to 180 px |
| Light | one sun from the upper left: warm key, cool shade, thin sunlit edge, shadows to the lower right |
| Font | Alegreya and Alegreya SC, open licence (OFL), in fonts/ |

## How it is made
- Room and stage paintings, people, boss, portraits: AI-generated from written descriptions. No image from any other game was supplied, and no game, studio or artist was named in the new prompts.
- src/hd.py (figures, light, shadows), src/scenes.py (the screens), src/ui_hd.py (interface, drawn as vector shapes), src/compare_hd.py. They expect their files in scratch/w. No Blender in this version.

## Not proven or still weak
- Movement test done: 16 drawings in two sheets of 8, face, clothes and axe held steady with no redraws. One frame lost its back boot behind a neighbour's axe and was repaired from the frame beside it (src/caz_anim.py). Ask for wider gaps in long lunges.
- The run has a slight foot slide: drawings 2 and 3 of each step plant the foot in the same place.
- Severine and the Crane are still single drawings that only bob. A full moving party is unproven, and so are front and back views.
- The battle ribbon shows two fighters plus the next action. Four fighters need a tighter layout.
- The room is one flat painting. Things that characters walk behind must be cut out as separate layers.

## Cost
- 2,655 credits spent on 13 images, of 2,900 approved (2,300, then up to 600 for this test). Account counter 38,715 of 40,000; the plan refills about 24 January 2027.
- Measured: one sheet of 8 drawings costs 510 credits, 255 while the half-price offer lasts (37 images left on it).
- Full game, rough: 2,400 drawings is about 300 sheets, 153,000 credits, about 31 US dollars at 10.2 cents a sheet if nothing is redrawn, double that with one redraw each. Room paintings are about 190 credits each on top. The current plan gives 40,000 credits a month, so the characters alone take about four to eight months of it, or a bigger plan.

## Selling the game
- Steam requires disclosure of AI-made content that ships in the game. US copyright on raw AI images is weak.
- Commercial rights under the current ElevenLabs plan are NOT confirmed. Check before release, with a games lawyer.

# Sprite sheets, status (31 December 2026)
This part is newer than everything above it. The method is `sheets/HOWTO.md`: one 3D model per character, posed afresh for every drawing and turned into pixels. Free, no credits.

**Approved by the person, 09:32 UTC ("Yes to both.")**: Briska's design (green climbing coat, headscarf, dark curls), and Caz's movement in `sheets/caz/caz_moving.mp4`, which settles the method and the timing.

**Finished, not judged yet**
- Three fighting styles each for Caz, Severine and Briska: `sheets/<hero>/style-2/`, `style-3/` and `<hero>_three_styles.png`. The first sheet is style 1.
- Caz's second clothes on all 229 drawings: `sheets/caz/clothes-2/style-1` to `style-3`, compared in `sheets/caz/caz_two_clothes.png`.
- Caz's two heavy swings with the back turned: `sheets/caz/second-version/`.
- Pottle: `sheets/pottle/`.
- Lying-down and getting-up drawings of Caz's first sheet redrawn, because the axe tip was cut off by 7 pixels.

**Suggested, not approved**: style 2 unlocks at the third bond note and style 3 at the fifth. When the second clothes appear is open until the story revamp.
**Checked**: every Caz drawing by eye on the sheets, and none touches the edge of its cell. Nobody has seen the new styles moving yet.

**Look settled, 10:06 UTC.** A smoother, sharper look was tested on Caz (`look-test/`). The person's words: "KEEP THE APPROVED LOOK". The pixel look stays for every character.
