# Texture library

Textures that wrap round any curved part and are meant to look right at any print angle. They are real modeled shape, so they don't depend on slicer settings.

![Samples close up](images/texture-shapes-close-up.png)
![The sample plate](images/texture-shapes-plate.png)

The flat samples 1 to 13 are in [texture-tiles](../texture-tiles/).

| No. | Name in `skins.py` | Spacing, mm | Depth, mm | Feel |
|---|---|---|---|---|
| 14 | (none) | | | smooth, for comparison |
| 15 | `stipple` | 1.05 | 0.34 | fine rounded bumps |
| 16 (22 failed) | `leather` | 1.2 | 0.32 | **default leather**: the tight grain of tile 4. Not for level faces printed face up |
| 10 | `coarse_leather` | 2.15 | 0.38 | pebbled, coarse leather: the big grain of tile 10 |
| 17 | `pebble` | 2.6 | 0.50 | rounded stones |
| 18 | `hammered` | 5.0 | 0.50 | broad shallow facets (cut as HAMMER) |
| 19 | `dimple` | 3.3 | 0.50 | round dents |
| 20 | `flow` | 2.7 | 0.42 | wandering lines, like a fingerprint |
| 21 | `web` | 3.8 | 0.40 | thin raised ribs round irregular cells |

## The owner's verdicts (27 December 2026, printed tiles 1 to 13)
- Leather: use tile 4's tight grain. Tile 10's grain is too large, so it is now "Coarse leather".
- Curved parts: plain (tile 1) over fine grain (tile 2).
- Favorite to feel: 7 satin. Feels great: 2 fine grain. Great: 9 maze. Good: 11 weave. Looks cool: 8 rings.
- Rejected: 12 diamond ("practically sandpaper"). Don't use it.
- Plate 0.3, printed 28 December 2026: "no lines; looks great" for the plate as a whole.
- **Gently curved tops:** 14 smooth and 18 hammered show the layer steps, "banding like the lines of a contour map". 19 dimple probably does too (the owner's "19 too" can be read either way). 15 stipple, 16 leather, 17 pebble, 20 flow and 21 web are "pretty good at hiding" it, so use one of those there. Not tried: thinner layers near the top for smooth parts.
- **Failed: 22, the tight leather on a level face printed face up. Don't use the tight leather on level faces that face up in the print.** Use ironed satin (7), maze (9) or coarse leather (10) there, or print that face standing. `skin()` now stops with an error if you try it with `up` given.

## Put a texture on a part
```python
import sys, trimesh; sys.path.insert(0, 'texture-library')
from skins import skin
part = trimesh.load('part.stl')                       # closed mesh, mm
out = skin(part, 'leather')                           # or skin(part, 'leather', pitch=2.0, depth=.45)
out = skin(part, 'leather', keep=lambda p, n: (p[:, 2] > 1).astype(float))   # weight 0..1 per point: 0 leaves it alone
out = skin(part, 'leather', up=(0, 0, 1))             # say which way is up in the print, for curved parts
out.export('part-leather.stl')
```
Needs numpy, scipy, trimesh, manifold3d. A smooth weight in `keep` fades the texture out instead of ending it in a step.
- Mask off mating faces, snap fits, threads, hinge pegs and the face on the plate. Walls should be about 1.6 mm or more: textures cut up to 0.5 mm inward and never add to the outside.
- Mesh first, then texture: apply it to the finished part, last.
- Afterwards run the usual print checks. On gently sloped tops the 0.16 mm layer steps compete with the texture; hammered and dimple hide them poorly, the other five well (see the verdicts).

- `up` is for the tight leather on curved parts. It joins the grains that face up into groups of up to three, so fewer print as separate dots (about 350 pieces per 40 mm tile instead of 800). On level faces that was not enough: tile 22 failed. How it failed isn't recorded in detail; the camera showed a ragged, stringy top and what looked like a lifted corner (it had no brim). On gently curved tops it worked: the owner counts 16 among the ones that hide the layer steps well.

## Sample plate 0.3 (current)
Print file: [`print/texture-shapes-0.3-asa.3mf`](print/texture-shapes-0.3-asa.3mf). 17 pieces: a small handle (33 x 25 x 46 mm, printed standing) and a low lid-like shape (46 x 31 x 13 mm), each in the 8 surfaces, plus flat leather tile 22. Number under each piece.
Black Generic ASA, P1S 0.4 nozzle, textured PEI, 0.16 mm High Quality, settings from console lid 0.7.1, seam at the back, no supports, printed layer by layer. Curved pieces: 3 walls, 15% infill, 5 mm brim on the handles only. Tile 22: 2 walls, 40% infill, no brim. Preheat the chamber.
Rough slice in PrusaSlicer with similar settings (not Bambu Studio): about 8 h 47 min, 107 g.
Checked: 3MF read back, all 17 pieces closed, no floating or unsupported areas; thin-grain warnings on the low leather shape (5) and tile 22 (9). Printed 28 December 2026 after about 2 hours of preheat (Bambu Studio: 10 h, 102 g). Leave tile 22 off the next one.


## Rebuild
`source/shapes.py OUT print` and `source/flat_leather.py OUT/t22_leather_up.stl`, then `source/plate.py LID_0.7.1.3mf OUT new.3mf thumb.png`. `source/stairs.py in.stl out.stl` simulates the layers. `close_up.py` and `plate_picture.py` make the pictures; their paths point to a scratch folder, so edit them first.
