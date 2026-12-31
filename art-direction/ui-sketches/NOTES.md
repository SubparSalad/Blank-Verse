# Interface sketches (2026-12-31)
Fifteen still pictures, 1280x720. **Sketches to react to. The person has approved none of them.** Nothing in the game was changed and no credits were spent.

| File | Shows |
| --- | --- |
| battle.png | Four-fighter ribbon, tags for friends off the screen, a Verse whose words ink in as it is sung, Let Go and Call |
| victory.png | Experience on a stave, what was found, a new Flourish put on a button without opening a menu |
| dialogue.png | Portrait and cream slip for the speaker, amber slip for a Graver in the scene |
| choice.png | Townsperson with a name and no portrait, and a two-line choice |
| main-menu.png | The open Songbook: contents page left, the party right, eight page markers |
| equipment.png | Before and after number, one button for the best of everything |
| flourishes.png | The Graver's bond as five notes on a stave, slots set in place |
| shop.png | Buy and wear in one press, or just buy |
| save.png | Asks before writing over a used page, old and new side by side |
| items.png | What each thing is for, and the health each friend would have after eating it |
| orders.png | One order for each friend, with a picture of what the order does |
| songbook.png | The song so far with its empty seventh verse, open errands, finished ones, how the town sings it |
| camp.png | The fire, the pot, and what a meal would do for each friend |
| options.png | Volumes in notes, Pottle's lid as three pictures, the buttons |
| aside.png | The axe hums, the talk happens in place, walking on ends it |

## Shared idea
The menu is the open Songbook lying over the paused game. The cursor is Pottle's lid. Verve is four notes of 25. Bond is five notes: Strangers, Acquainted, Company, Friends, Old Friends.

## Not real yet
- Zenobia and Briska have no painted portraits, so their places are labelled empty frames.
- battle.png uses the Crane with a level 16 party of four because the Crane is the only painted foe that fits. In the story it is fought much earlier.
- Prices, items, stats and most lines come from the game's data. Written for the sketches: "It hardly smells of fish.", "A coat with opinions.", "Small iron plates on a wool coat. It rattles on the stairs.", "Well sung!", the lines on the save page, "The axe Caz pulled out of a Rest.". Ottoline's line in dialogue.png is shortened from the script.
- Buttons in the pictures that the game does not have today: "Mend everybody" (items), "Give it to all" (orders), the errand list and "Show me on the map" (songbook), voice volume, word size and "Set the buttons" (options). "Best of everything" (equipment) and "Buy, and Caz wears it" (shop) are also new.
- orders.png and camp.png use the new Caz from art-direction/sheets/caz. The first ten use the earlier, larger drawings. Severine is still the earlier drawing everywhere.
- The small food drawings, the pot and the fire were drawn for these sketches.

## Rebuild
Put `src/book.py` and `src/uis.py`, `src/uis2.py` (here), `art-direction/src/*.py` and `docs/source/scripts/*.py` in scratch/w/src, the paintings and masks in scratch/w/gen (see docs/source/NOTES.md), the fonts in scratch/w/fonts with .ttf copies in fonts/ttf (fonttools, for measuring text). Needs scipy, opencv-python-headless, fonttools, brotli and headless Chrome. Then `cd scratch/w && python3 src/uis.py menu equip flour save fight victory talk choice shop2 aside` and `python3 src/uis2.py items orders song camp options` (Caz frames from art-direction/sheets/caz/frames copied to scratch/w/gen/cz); pictures land in scratch/w/hd.
