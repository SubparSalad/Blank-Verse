# Hourglass Wasp
- `hourglass-wasp_sheet.png` labelled sheet, twice game size (big bosses at game size). `hourglass-wasp_grid.png` transparent grid, one row per action. `frames/` single drawings. `hourglass-wasp.json` cell size, ground point, rows and hold times. `hourglass-wasp_moving.mp4` game-speed clip on a stand-in stage.
- Faces left, as foes do in battle, lit from the upper left like Caz. Do not mirror the picture for the other side: ask for a right-facing render, the model can do it.
- One 3D model, posed afresh for each of the 36 drawings. Same light, scale and outline as Caz. No credits spent.


## How it fights
- A wasp built like an hourglass. Sand runs from its top glass to the bottom one, and the player can see how much is left (`Sand runs out`).
- **Sting (Attack 1):** draws up with the sting forward, then dives.
- **Sand pour (Attack 2):** only with a full tail. Sprays its sand in a blinding stream.
- **The opening:** when the top is empty it has to turn over and hang upside down while it refills. It cannot attack and takes extra damage.
- Holding it in time stops the sand too.

## Effects it needs, on their own layer (for "Draw battle effects")
- A thin trickle of sand grains inside the waist (optional, at game size it may not read).
- The sand stream and the cloud it makes where it lands (Attack 2).
- A small flash at the sting when Attack 1 lands.
- A small spill of sand where it lies beaten.
