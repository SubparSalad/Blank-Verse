# Farm and village animals: the tools
Free, no credits. Nothing here changes the shared tools. Last updated 2026-12-31.

## Set up
1. Make a working folder on your own disk. Copy in `../tools-foes/` (renderer, `kit.py`, `pal.py`, `quad.py`, `lib/`, `fonts/`), then these files over it. `pip install scipy`.
2. For the size comparison put a cropped `milkmaid.png` and `caz.png` in the folder. Without them the sheet still builds.
3. `python3 horse.py x` draws every pose to `scratch/cart-horse.png` and lists drawings that touch their cell. `python3 horse.py go` makes all coats and copies the sheet to `sheets/cart-horse/`.
4. `python3 z.py horse Horse bay 'Grazes:0,1;Rears:2' 4 3` shows single drawings enlarged in `scratch/z.png`.

## Files and how to run them
- `critter.py` four-legged body: poses, walk, gallop, folded legs, lying, ears, eyes, hooves. `tack(n,q)` is a hook drawn last, for saddles, harness, props.
- `equine.py` shared by `horse.py` and `donkey.py` (`go`, `go load` for the basket donkey; class `Loaded` shows how to use `tack`).
- `cat.py`, `dogv.py`, `sheep.py` (`go lamb`), `pig.py` (`go piglet`), `cow.py` (`go calf`), `goat.py` (`go kid`).
- `fowl.py` two-legged body: `python3 fowl.py hen go` (also rooster, chick, goose, duck, duckling). Wings, swimming (nothing is drawn below the water line), nest.
- `rabbit.py` its own small body; it hops.
- `farmsheet.py` builds and ships a sheet. `lay.py` draws poses in parallel. `z.py` is the magnifier.

## Rules that work
- One new drawing per pose, held. Neck and head angles are angles in the world.
- Every animal gets its own habits, a sleeping pose and a "Held in time" drawing. No battle rows.
- Drawn height in pixels, ground to the top of head, horns or ears, standing side on (our people are about 80, Caz 90): cart-horse 92, donkey 77, cow 63, village-dog 53, milk goat 54, harbour-cat 45, sheep 44, goose 42, calf 39, rooster 38, pig 36, lamb 34, goat kid 32, hen 29, rabbit 28, duck 26, piglet 22, chick 15, duckling 14.

## Done (20 sheets, not yet judged by the person)
harbour-cat, village-dog, sheep, lamb, pig, piglet, cart-horse, donkey, donkey-baskets, cow, calf, hen, rooster, chick, goose, farm-duck, duckling, milk-goat, goat-kid, hutch-rabbit.

## If more is wanted
Puppy and kitten; an ox; a pigeon-free dovecote belongs to the wild animals thread, not here. Effects (dust, splashes, ripples) are not drawn into the body.
