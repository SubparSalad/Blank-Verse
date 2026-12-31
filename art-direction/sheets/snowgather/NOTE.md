# Snowgather
- `snowgather_sheet.png` labelled sheet, twice game size (big bosses at game size). `snowgather_grid.png` transparent grid, one row per action. `frames/` single drawings. `snowgather.json` cell size, ground point, rows and hold times. `snowgather_moving.mp4` game-speed clip on a stand-in stage.
- Faces left, as foes do in battle, lit from the upper left like Caz. Do not mirror the picture for the other side: ask for a right-facing render, the model can do it.
- One 3D model, posed afresh for each of the 33 drawings. Same light, scale and outline as Caz. No credits spent.


## How it fights
- A snail that rolls itself a bigger shell out of snow. Left alone it grows (small, middle, big: `Idle, small`, `Idle`, `Idle, big`, and `Grows`).
- The attack rows are drawn at the middle size.
- **Roll (Attack 1):** tucks in and rocks back, then rolls over the hero. A bigger ball hits harder.
- **Slam (Attack 2):** rears up with the ball and drops it. Slow to lift again.
- **The opening:** break the snow. A tiny shell is left and it is soft until it can roll up new snow.
- Keep it from growing: hitting it often stops the next size.

## Effects it needs, on their own layer (for "Draw battle effects")
- Snow spray behind the ball while it rolls.
- A burst of snow where the slam lands.
- The ball breaking into chunks when the snow is knocked off.
