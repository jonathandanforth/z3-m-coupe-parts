# Texture sample tiles 0.1

![Tiles](images/texture-tiles-close-up.png)

13 tiles, one print, black ASA, P1S 0.4 mm nozzle, textured PEI. Print file: `texture-tiles-0.1-asa.3mf`.
Base settings come from the console lid 0.7.1 file (0.16 mm High Quality, Generic ASA 260/100 C), with supports and prime tower off, 40% gyroid.
Printed layer by layer; each tile is its own object with its own settings. Number and name are cut into the back of each tile.

| Tile | Printed | Setting that makes the texture |
|---|---|---|
| 1 Plain | standing, face out | none |
| 2 Fine grain | standing | Fuzzy skin painted on the face: thickness 0.12, point distance 0.4 (the lid's grain) |
| 3 Coarse grain | standing | Fuzzy skin painted: thickness 0.30, point distance 0.6 |
| 4 Leather | standing | modeled: cells about 1.3 mm, creases 0.28 deep |
| 5 Ribs | standing | modeled: 1.6 mm pitch, 0.45 deep |
| 6 Plain | flat, face up | top surface pattern Monotonic line |
| 7 Satin | flat, face up | Ironing: top surfaces, flow 10%, spacing 0.15, 30 mm/s |
| 8 Rings | flat, face up | top surface pattern Archimedean Chords |
| 9 Maze | flat, face up | top surface pattern Hilbert Curve |
| 10 Coarse leather (marked LEATHER) | flat, face up | modeled: cells about 2.3 mm, 0.32 deep (2 layers) |
| 11 Weave | flat, face up | modeled: 2.4 mm twill, 0.48 and 0.32 high |
| 12 Diamond (rejected) | flat, face up | modeled: 4 x 2.8 mm, 0.48 high (3 layers) |
| 13 Pebble | flat, face down | the textured plate itself |

Standing tiles: 4 walls, 5 mm outer brim, seam at the back. Flat tiles: 2 walls, no brim.
`stl/` has the true print shapes. The 3D page's shapes are previews with the slicer textures drawn in: don't print those.
Leather size was judged from the owner's photo of the console and handbrake (lid length used as the scale), so it is approximate.
Rebuild: `source/tiles.py OUT print`, `source/tiles.py OUT preview`, then `source/make_print.py LID.3mf OUT_PRINT OUT.3mf THUMB.png`.
Rough slice in PrusaSlicer with similar settings (not Bambu Studio): about 4.5 h, 71 g.

Printed 27 December 2026. The owner's verdicts, and tile 22 (tight leather face up, failed in print on 28 December), are in `../texture-library/README.md`.
