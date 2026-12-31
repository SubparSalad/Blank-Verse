# Wild and shore animals: tools and where things stand

The list for this round is finished (2026-12-31). Nothing is half drawn.

## Finished, not yet judged by the person
32 sheets, one folder each in `sheets/`. All at a glance: `sheets/wild-animals-lineup.png`.

- Woodland: birch-buck, birch-doe, birch-fawn, bracken-fox, field-rabbit, snow-hare (titled Snow Rabbit), red-squirrel, hedgehog, brock-badger, tawny-owl, robin, bluecap, thistle-finch
- Mountain, marsh and river: meadow-marmot, mountain-kite, grey-heron, river-otter, kingfisher, reed-frog, river-carp, brimstone-butterfly, azure-butterfly, ember-butterfly
- Shore, sea and town: shore-gull, harbour-seal, seal-pup, bay-dolphin, striped-perch, coral-wrasse, button-crab, street-pigeon, white-dove

Each folder holds `sheet.png` (labelled), `grid.png` (transparent, for the engine), `grid.json` (cell size, foot point, hold times in 1/60 second) and `frames/`. Side views face right; mirror for left. No battle rows: they never fight. Splashes, dust and leaves are not drawn into the bodies. Water and burrow poses are cut off at the ground line, so an effect or a hole must cover the edge.

## Running it
Needs Python with numpy, pillow and scipy. Copy this folder to a local disk first.

    python3 birds.py x robin        quick look, first drawing of every row, to scratch/robin.png (Z=4 sets the enlargement)
    python3 birds.py x all robin    every drawing
    python3 birds.py robin          the finished sheet, to out/robin
    python3 -c "import wlay; wlay.ship('robin')"    copies it to its folder in sheets/

- `wild.py` body builder for four-legged animals, `birds.py` body builder for birds, `wlay.py` sheet maker.
- `rabbit.py`, `deerfox.py`, `small.py`, `birds.py`, `bigbirds.py`, `sea.py`, `more.py` (badger, kite, butterflies) hold the animals.
- `kit.py`, `pal.py`, `quad.py`, `beasts.py`, `lib/`, `fonts/` are unchanged copies from the other tools folders.
- `overview.py` makes the line-up picture.
- In a pose, `pitch` tilts the animal and `cam` tilts the camera. Mixing them up was the one bug that cost time.
