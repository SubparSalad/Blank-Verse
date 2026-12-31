# Set up the hero tools in a fresh container
The scripts look for their files under `scratch/w`, so copy them there. Don't change the copies in this folder: several threads import them.

```
mkdir -p scratch/w/h scratch/w/sk scratch/w/s3/out
cp art-direction/sheets/tools-heroes/*.{py,c} scratch/w/h/
cp art-direction/sheets/tools-heroes/fonts/*.ttf scratch/w/sk/
cd scratch/w/h && gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC sdf2.c -o libsdf2.so -lm
export OMP_NUM_THREADS=1
```
Needs Python with numpy, Pillow (and scipy if core2.py asks for it).

- `python3 tor_acts.py 0 9 2 7` previews rows 0 to 8 at double size, 7 across, into `scratch/w/h/v.png`, and lists limbs that can't reach and drawings that touch the cell edge. `eva_acts.py` works the same way.
- `python3 tor_acts.py make` writes the full sheet to `scratch/w/s3/out/torquil` (about 45 seconds on 4 cores).
- `styles.py` is the shared command line for styles 2 and 3. `zen_styles.py` is the worked example: `python3 zen_styles.py test` draws the three Ready poses in colour and as black shapes, `2 0 6 2 7` previews rows of style 2, `make 2` writes the sheet.
- A pose: `pel` hips, `fR fL` feet, `hR hL` hands, `eR eL` which way the elbows point, `aR aL` which way the hands point, `gR gL` hand shape, `yaw` body turn (0 is side on facing right, 90 faces us, negative shows the back), `hyaw` extra head turn, `twist` shoulders against hips (negative brings the right shoulder forward), `wind` pushes cloth and hair, `flare` opens the skirts. World axes: x to the enemy, y up, z to us.
- `out.py` now puts anything drawn on the layer called `fx` into `grid_effects.png` and its own files in `layers/`, so `grid.png` holds the figure without effects.

## New fighters
`cast.py` holds six more bodies (tailor, anchorwoman, falconer, fandancer, standard, harvester) and shared limbs; `castv.py` previews them, `lineup.py` draws the line-up, `tai_acts.py` holds the Tailor's poses. What comes next: `../new-fighters/NEXT.md`.
