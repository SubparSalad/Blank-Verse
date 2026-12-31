# Blank Verse: build progress
**State: STOPPED 2026-12-31 07:01 UTC on the person's word ("... and then stop work"). Source is saved and working. Newest packaged build: 0.2.0-ch1.** Engine: Godot 4.8, own Linux and Windows builds.

## Done
- Chapter 1 test build 0.1.0-ch1 for Linux and Windows, placeholder art: builds/ (what was checked and known faults: builds/BUILD-0.1.0-ch1.md).
- Test build 0.2.0-ch1 in the approved modern layout: 1280x720, 640x360 world layer, new dialogue window, battle display for one to four fighters, menus, map, title (builds/BUILD-0.2.0-ch1.md).
- Chapter 1 runs unbroken from opening to chapter card with the automatic player.
- 14 Asides, 3 optional Underfoot errands, Smelling Salts in the shop.
- Fixed: many enemy attacks were cancelled and a fight could freeze forever; saved games put you back at the wrong spot; Asides ran at screen speed.
- All bosses rebalanced after the attack fix (hands-off player wins 4 of 5 or better at the intended level).

- Chapter 2 written in full (data/story2.txt, readable copy docs/chapter2-script.txt): 8 scenes, 6 duties with two pairs each, 23 Asides, 24 good mornings, townspeople, 5 song versions. Room plans in data/rooms2.txt. The automatic player finished it once start to finish on plain test floors, and all 12 duty pairings; chapter 1 replayed clean afterwards. Not in a build: its places have no pictures yet.

- Chapters 3, 4, 5 and the epilogue written in full (data/story3.txt to story5.txt; readable copies in docs/). With chapter 2 that is the whole story, opening to last line, about 30,000 words. Room plans in data/rooms3.txt to rooms5.txt. The automatic player has been through every story scene of chapters 3 to 5 on plain test floors, and through the whole game in one unbroken run (data/bot_all.txt), plus all 18 duty pairings in chapters 3 and 4.
- Ending works: the Let Go prompt, the last Good Morning menu asked twice, credits, the scene after them, and the filled-in B on the title.
- Matron Hush, General Drey, Warden Lull and the Steersman lowered to levels 27, 31, 37 and 41, because the story gives no fights between losing the Gravers and Matron Hush. The story also lifts anyone below level 25, 29, 34 and 38 at four rests.

## Since 0.2.0, not packaged
These are in the source (src/) only. No build contains them.

Player can notice in chapter 1:
- Menus fill the wide screen. The songbook's page list, purse, pot, day and play time stay on the left; party cards are wide and show health, level, orders, bond with the Graver and what the next level needs. Shops, the well, cooking and camp show a portrait beside them.
- Songbook verse page: faces no longer overlap.
- World map redrawn: painted ground, roads and coast instead of coloured squares, moving water, cloud shadows, drawn trees, textured landmarks, sea to the horizon.
- New paper map (large and corner versions) with inked coast, mountains, woods and roads.
- Captain Brask lowered from level 5 to level 4. Simulated fights with nobody at the controls: level 3 won 1 of 8, level 4 won 13 of 14, level 5 won 8 of 8 (before: level 4 lost all 8). Level 4 takes about two and a half minutes.
- Battle feel: every ordinary hit you give or take pauses a tenth of a second, heavy hits longer, friends' hits less; the struck figure shudders; chips fly off blows and dust off running, landing and heavy swings; after-images on Flourishes; a clean guard rings and flashes; heavy enemy attacks give a warning sound; Let Go pauses a quarter second, then numbers drop one by one with a drum note each and the total last; the last foe falls in slow motion.
- Buttons pressed during a hit pause are kept, not lost.
- Three new sounds: footstep, landing, warning.

Written but not playable in a build (no pictures yet):
- Chapters 2 to 5 and the epilogue, all duties, ending, credits, filled-in B on the title after finishing.

Checked: chapter 1 played start to finish by the automatic player with no errors after all of these changes; menus and map seen in screenshots; normal fights at levels 4 and 6 won 12 of 12. Not checked: the new battle effects were only seen in one still picture and the new sounds have not been listened to; chapters 2 to 5 have not been replayed since the battle changes.

## If work continues
Pack a new chapter 1 test build (build.sh 0.3.0-ch1) with build notes. Look at the battle effects in motion first. Side content (more Asides, letters, New Game+, licence texts) comes after that.

## Not done or not verified
- Finished figures, rooms and battle stages for the whole game: wait for an approved way to animate. Until then chapters 2 to 5 are in no build.
- Caz still wears the axe on his back in the scenes where he has given it away (needs a drawing without it).
- Windows build never started on Windows. Music not listened to. No gamepad test, no human playthrough. Final balance.
- About half of the planned 140 Asides exist (71).

## How to work on it
Work copy . (may be lost; restore from src/). Edit code/*.gd; tools/gdx.py expands it into game/src/. chk.sh = compile check, run.sh = run, sim.sh = battle simulations (chk.sh needs chk.gd at scratch/chk.gd). tools/world.py makes the map and tools/worldart.py paints it (ground, trees, paper maps), tools/parse_rooms.py the rooms.
build.sh <version> packs both builds into out. sims.sh N fights... runs simulations four at a time. data/bot_c1.txt is the full chapter run; bot_ui1 to bot_ui5 take screenshots.
Interface art: tools/uikit.py (needs Chrome), portraits: tools/portraits.py, battle stages: tools/stages.py. Interface layout: code/ui.gd (mode() = plain pixels, menu_mode() = old 320x240 units at three times the size). Rooms and fights are laid out in 320x180 units drawn at 2x in a 640x360 view, so final art goes in at double resolution.

tools/lint_story.py checks all story text (jumps, sounds, people on stage, banned words). tools/blankrooms.py on = plain test floors for places without a picture, off = remove (build.sh always removes them). data/bot_c2.txt = full chapter 2 run, bot_duty2.txt = its duties. After editing data/story*.txt copy them to game/data/.
