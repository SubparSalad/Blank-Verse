# Faults found while writing the player guides (0.2.0-ch1, 2026-12-31)
Nothing was changed in the game. Line numbers are from the code packed in 0.2.0-ch1.

1. Captain Brask, lever: holding him in mid-pull does not stop it. `release()` in battle.gd (line 1016) moves the interrupted move on to 7 ticks before it lands, so the lever drops as soon as the Hold ends. Found by reading the code, not seen in play.
2. Menu, Camp: the message says "Camp on the open road, or at a well." Camping works on the road, in Gran's Hut and in The Big Toe, not at wells.
3. Options help: "J attack or cancel text". J does nothing in a conversation; K and L do.
4. Flourishes placed "+Q" or "+E" also do the Line Break (5 Verve) or the touch.
5. "Try again, gently" sets the difficulty to Story and leaves it there.
6. Songbook, Song versions: the name table is empty, so the page shows the raw word "strand".
7. Chapter 1 has nothing that refills the pot (4 things at the start).
8. A dish says its effect lasts "until the next rest", but only the inn clears it, not sleeping in camp.

Checked at the same time: the packaged Linux 0.2.0-ch1 file was run by the automatic player from start to end once (finished); a save made in 0.1.0-ch1 opened correctly in 0.2.0-ch1 (one test, Linux).
