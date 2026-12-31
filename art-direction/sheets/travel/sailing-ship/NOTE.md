# Small sailing ship
A small two-masted ship: square sails on the foremast, a gaff sail and jib, a stern cabin with windows and a lantern, a wheel on the quarterdeck, a gangplank. The hull, sails and flags are also saved as separate layers.
- `sheet.png` labelled sheet. `grid.png` transparent grid, one row per action. `frames/` single drawings. `sheet.json` cell size, ground point, rows, hold times in sixtieths of a second, and for every drawing the points where people stand or sit.
- `front/` only the parts nearer than the people aboard: draw the boat or cart, then the person, then this.
- `water/` the broken light line of water round the hull, on its own layer.
- `hull/` the ship and its standing rigging with no sails, flags or people.
- `sails/` only what the sails and yards add; lay it over `hull/`.
- `flag/` only the flags; lay it over `sails/`.
- Side views face right; mirror them for left, as with the townspeople.
- 38 drawings, each one posed afresh from one 3D model in the same light, outline and scale as Caz. No credits spent.
- To change the sails without redrawing the ship, draw `hull/`, then `sails/`, then `flag/`. `img` (frames/) also has the crew aboard.
