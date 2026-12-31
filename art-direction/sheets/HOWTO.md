# How the free sprite sheets are made
One proper 3D model per character, posed like an actor, shaded straight onto small pixels in the approved palette. No credits, no cut-outs, no in-between frames: every drawing is a whole new render of a strong pose.

1. `tools/sdf.c` is the renderer (build: `gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC -o libsdf.so sdf.c -lm`; path is set at the top of `core.py`).
2. `tools/core.py` has the building blocks: cones, ellipsoids, boxes, rings, flat plates (blades), cloth, colour ramps (`Mat`, dark to light, with optional patterns), two-bone limbs, and `render()`, which picks one tone per pixel, adds inner lines and a tinted outline.
3. `tools/caz.py` is a character: colour ramps, head and hair, hands, legs, weapon, `build(pose)`, face marks. Copy it and change the parts for a new character. One unit is one game pixel; Caz stands 90 tall.
4. `tools/acts.py` is the pose list. A pose gives the hips, both feet, both hands, lean, twist, head turn, wind on the coat and where the weapon points. Limbs work themselves out. Each row has hold times in 1/60 second.
5. Cells are 160 by 152, ground point at 70 from the left and 16 from the bottom. Single frames are in `<name>/frames/`.
6. Always look at the figure enlarged, then inside the battle with `tools/scene.py`, beside `art-direction/modern/battle.png`.

What matters: one strong colour, big boots and hands, chest opened toward the viewer (yaw about 42 in battle), weight low, coat thrown by the movement, a held wind-up and a held hit.

## Update, 09:16 UTC: shared body, poses and sheet maker (use these instead of copying caz.py whole)
- `human.py`: `class Spec` with hooks `head, leg, trunk, lower, arm, weapon, onback`, sizes, eye and brow colours, glasses. `build(spec, pose)`, `shot(spec, pose)`. Helpers: `basehead, fist, openhand, boot, tails`. `caz.py` is the worked example.
- Faces: grin, shut, talk, happy, calm, hurt, shock, sad, angry, sleep.
- `poses.py`: `town()` gives the shared town rows (stand, walk in three directions, talk, surprise, laugh, sad, angry, think, nod, sit, sleep); `turn(pose, yaw)` turns a town pose. `Spec.k` scales the poses for height.
- `caz_acts.py`: a full battle set for a two-handed weapon. In a pose, `wpn=(grip, direction, side)` replaces the old `axe=`.
- `sheet.make(spec, rows, folder, title, groups)` writes grid.png, grid.json, single frames, body and weapon layers, and labelled sheets.
- `core.py`: single dark specks between hair locks are now removed. Nothing else in it changed.
- All characters are adults, 18 or over.

## Drawing advice from the research (31 December 2026)
Advice from the finished studies, not approved by the person. Use it where it fits the sheet you are on; don't redo finished work for it.

1. Size: about a quarter of the screen height (90 of 360 pixels) for Caz. Run 6 drawings, attacks 5 to 7. No extra in-betweens inside a strike.
2. Every heavy swing has at least one drawing where the back or shoulder faces us.
3. Arc, sparks, dust and glow are separate layers, never drawn into the body. The arc has our own shape, not a flat red crescent.
4. Hurt: one strong thrown-back drawing, one landing, one lying flat.
5. Ready pose: feet still, only hair, cloth or gem moves. Each hero has one waiting habit of their own.
6. Every hero has a plain standing drawing facing down, side and up, and a version without the weapon (the Gravers are given up in chapters 3 to 5).
7. Bosses: one superb body with moving parts on separate layers. Giants about 2.5 times Caz's height, up to 58% of the screen.
8. People held in the stopped second need one still drawing each.
9. Judge a sheet inside a lit scene, never on white.

## Three styles for every hero (31 December 2026, 09:40 UTC, all six heroes follow this)
The person's words: "I want multiple different stance and action animations/designs. I don't want it to all just be 1 through the whole game."

**The idea.** Each hero has three fighting styles. A new one arrives as the hero and the Graver get to know each other, so it follows the bond (five notes) and not the story. It works whatever the story becomes. Suggested, not approved: style 2 at the third note, style 3 at the fifth, and the player can go back to an earlier style in the menu.

| Style | What it says | How it must look |
|---|---|---|
| 1, Learning | They have only just met. The weapon leads. | The first sheet, unchanged. Low, wide, two hands, effort in every swing |
| 2, Trusting | The hero leads and the weapon answers. | A different outline at a glance: weapon carried in another place, body more upright, at least one attack that is not a swing (a jab, a kick, a push) |
| 3, Together | Nobody can tell who is leading. | A different outline again: open or side-on, calm, fewer drawings wasted, one attack that turns fully or changes hands |

**The test.** Fill the three Ready drawings in black. If you can't tell them apart, one of them is wrong.

**New drawings for each of styles 2 and 3 (about 45):** Entrance 3 to 4, Ready 4, Waiting habit 4, Run 6, Attack 1, 2 and 3 at 4 to 6 each, Air attack 3, Guard and struck 2, one Flourish of its own 5 to 7, Victory 3 to 4.
**Shared by all three styles, do not redraw:** Dash, Jump, Hold a foe, Let Go, Line Break, Use an item, all the hurt, knocked down, dizzy and fallen rows, the big last Flourish, and every town row.

**Timing.** Keep the approved numbers: strong drawings held, nothing in between. Style 2 may be a little slower and heavier, style 3 a little quicker to cut in, but every strike drawing stays at 14 to 26.
**Names.** Folder `sheets/<hero>/style-2/` and `style-3/`, each with the same files as the first sheet. In code, a file `<hero>_styles.py` that imports the first sheet's poses.
**Clothes.** After the styles, one second set of clothes per hero. The body and the weapon keep their shape, so every pose is simply drawn again.

## What the sprite references teach (31 December 2026, 10:00 UTC; heroes, townspeople and foes)
Seen: the 23 pictures on the mod page the person sent (small game sprites beside smoother redraws), their group picture, and the two status pictures with a big portrait next to a small sprite. Lessons only. No costume, face, hairstyle or pose from them may appear in our work.

**Why the small figures read at once**
1. One head shape per person. Cover the body with your thumb: hair, hat or headgear alone must still name them. Nobody shares a head outline with anybody else on the same screen.
2. One main colour, one accent. The main colour fills about two thirds of the clothes. The accent is small, much brighter or of the opposite warmth, and sits at the neck or the waist, where movement shows it off.
3. Light over dark, or dark over light. An open outer layer over a shirt of clearly different brightness splits the chest into three clean blocks. Two layers of similar brightness turn to mud at our size.
4. Three materials you can tell apart: cloth (soft steps), leather (darker, one highlight), metal (almost black beside almost white, only 1 to 3 bright pixels).
5. One loose piece that trails: scarf end, sash, coat tail, braid. It tells the direction of every movement. One is enough, two compete.
6. Sleeves, gloves and boots end in a band of another colour. That is what makes hands and feet findable in a fast attack.
7. The outline is a dark version of the colour it surrounds, never plain black.
8. Gear has a reason. A pouch, tool or patch tells the person's job. Decoration without a reason is the first thing to leave out.

**From a detailed portrait to a small sprite**
Keep: hair colour and hair outline, the biggest block of clothing, the brightest trim (cuffs, collar, hem), one item at the belt.
Drop: fringe, stitching, stones, buttons, anything thinner than one pixel.
Exaggerate by about a quarter: head, hands, boots, and the one item at the belt.

**Foes**
9. A dull body with one spot of strong colour (eyes, core, wing edge). The eye goes there first, so put it on the part that attacks or can be hurt.
10. Lopsided outlines are more interesting than even ones: one large limb, one raised wing.

**The surprise:** the smooth redraws keep exactly the same outlines and colour blocks as the tiny originals. The design does the work, not the number of pixels. Fix the outline and the colour blocks before adding detail.

**Quick check for every new sheet**
- Shrink the standing drawing to half size: can you still say who it is?
- Make it grey: do coat, shirt and trousers still separate?
- Put it in a row with four others in black: is each one different?

## A second set of clothes, and newer tools
- The body, the weapon and every pose stay. Only the look changes, so one new model redraws every sheet: `make(NewSpec(), ROWS, ...)`, then the same with `STYLE2` and `STYLE3` from `<hero>_styles.py`. Make a new file `<hero>_clothes2.py` with a class that inherits from the first one. Don't edit the first model.
- Keep the head and the hair colour, so the person stays the same person. Change the outline of the clothes, not only the colours: a long coat becomes a short jacket, a skirt becomes trousers.
- Save to `sheets/<hero>/clothes-2/` with `style-1`, `style-2` and `style-3` inside, laid out like the first sheets.
- `smear.py`: weapon trail on its own layer. A pose may carry `smear`; `flat` (about .34) lays the trail round the body, `over=True` puts it in front.
- `stances.py <hero>`: the three stances side by side, in colour and in black.
- `handover.py <hero>`: the summary picture.
- Existing functions in `tools/` don't change any more, because many sheets import them. Add new ones beside them.

## Feet that stay planted (31 December 2026)

The first sheets of Caz, Severine and Briska let a planted foot drift 1 to 6 pixels between drawings, which looks like skating when it plays. The runs also covered uneven ground from one drawing to the next. Both are fixed in all nine sheets and in Caz's second clothes. Poses, look, drawing counts and hold times are the same.

- `tools/plant.py`: `from plant import steady`, then `rows = steady(rows, ready_pose, model)`. Small drifts of a grounded foot snap to one spot, attacks start and end on the Ready feet, and a run gets one ground speed. A real step of 7 pixels or more is left alone, and no leg is overstretched.
- `tools/caz_acts.py` and `tools/caz_styles.py` already use it. `sev_*` and `bri_*` in tools do NOT, because the second clothes threads import them: wrap the rows there (BATTLE, TOWN, STYLE2, STYLE3) and draw again.
- `tools/motion_check.py caz|sev|bri` lists what still slides. Paths at the top point at my workspace.
- Run speed for the engine, in sprite pixels per drawing: Caz 14.5, 14.5, 15 (styles 1, 2, 3). Severine 15.5 in all three. Briska 14.6, 13.2, 16.1. Move the figure by this much each drawing or the feet will slide.

**Next, paused because research comes first:**
1. Seven drawings touch the cell edge and may lose a few pixels: Caz Entrance 2 and Hullsplitter 5, Severine The Charge 2, Knocked down 2 and 3, Getting up 1, Briska Entrance 1.
2. Small slides left on purpose or for a later look: Severine Close Ranks, and the getting up rows.
3. Weapon almost hidden, to be looked at: Briska Entrance 2, Both Pockets 3, Out Before the Bell 1, Victory 4, and in style 2 Entrance 2 and Air attack 1.
4. One short plain movement clip per hero, on paper.
5. Second clothes for Severine and Briska need the same foot fix. Zenobia, Evariste and Torquil have not been measured.
6. Compare heroes, foes, townspeople and animals at game size, into LOOK-CHECK.md.
