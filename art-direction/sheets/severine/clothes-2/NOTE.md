# Severine, second clothes

Finished 2026-12-31. Waiting for review. 243 drawings: battle and town (143) in `style-1`, trusting (48) in `style-2`, together (52) in `style-3`.

Start with `handover_severine_clothes_2.png` (views, faces, colours, what to keep the same) and `severine_clothes_2_three_styles.png`.

## The clothes
Sky-blue wrap coat with a full skirt, a dark blue hem with one cream line and a pale violet lining. Cream blouse, bare hands, one burnt-orange sash, a leather notebook case, dark blue leggings, short tan boots. No cape, no gloves, no knee guards. Head, braid, body and spear are the same as in her first clothes.

## Swapping them in the game
Every grid has the same cells, foot point, rows, number of drawings and times as her first clothes, so the picture can be swapped by row number. Three row names differ because the old ones named clothes she no longer wears: "Straightens her cuffs", "Entrance, a turn of the coat" and "Attack 2, turns with the coat".

## Making them again
Follow `../../HOWTO.md` for the setup, then `python3 sev_clothes2.py make pages` in the tools folder copy. About two minutes. The skirt is worked out as cloth for each pose, so a new pose needs no drawing of the skirt by hand.

## Faults mended here that her first clothes still have
Nothing in the first clothes was changed.
- The spear shaft ran through her head or chest: Attack 2 sweep drawing 4, Close Ranks drawing 2, style 2 Attack 1 drawings 2 and 3, style 2 Air attack drawings 2 and 3.
- The spear's ribbon hung through the ground: Knocked down drawings 2 and 3, Getting up drawing 1.

To mend the first clothes, use `MEND` and `Floor` from `sev_clothes2.py`.

## Small weak spots left
- Stand Fast drawing 2: the amber covers her face, as in the first clothes.
- The Charge Nobody Ordered drawing 2: the tip of the spear touches the top of its cell, as in the first clothes.
- Style 3 dives: a few loose orange pixels from the sash.

## What comes next
Nothing until the person asks for sprites again. Then:
1. Hear what they think of this design, and change it in one place if needed (all 243 drawings follow).
2. Mend the nine drawings above in her first clothes.
