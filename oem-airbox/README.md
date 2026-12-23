# Original airbox

> **In progress. Not printed, not fitted, not run.** Good for checking the shape and for test prints. Several parts are still guesses, so don't treat it as a drop-in yet.

A replacement for the original airbox on the M Coupe with the US S52 engine, modeled from a phone scan and photos of a real one. It keeps the stock panel filter, the clip-on MAF joint, the inner inlet tube, the flared outlet and the sealed resonator arm.

![Overview](images/overview.png)

It is eight printed parts: front half, back half, inlet tube, outlet trumpet, sensor socket, resonator arm, leg and filter cover. The halves are glued along a tongue-and-groove seam. It reuses the original filter, spring clips and rubber mount.

## How close it is to the scan

Distance from the scanned surface to the model:

| Area | Half within | 80% within |
|---|---|---|
| Front chamber | 1.2 mm | 2.5 mm |
| Filter channel | 1.2 mm | 1.8 mm |
| Back chamber | 1.4 mm | 5.3 mm |
| Resonator arm | 1.1 mm | 3.9 mm |
| Outlet hump | 2.1 mm | 6.4 mm |
| Leg | 2.6 mm | 8.9 mm |
| Inlet mouth | 4.2 mm | 9.8 mm |

Fit in the car isn't proven. The bay scan only lines up with the box to about 8 mm.

## Where the sizes came from

- **Measured:** MAF 79.76 mm, rubber dome 31.63 x 27.14 mm, inlet mouth 89 tapering to 80 mm
- **Catalog:** Mann C 25 114 filter, 243 x 178 x 58 mm. Check it against your own.
- **Scanned:** both chambers, filter channel, port positions and angles, outside of the arm, mount positions
- **Guessed or read from photos:** the underside, inner inlet tube, trumpet bend (28°) and flare, clip seats, sensor seal and groove, rubber mount (M6, 25 x 20 mm), 2.6 mm walls, and the whole filter cover, which is a new screw-down design

What still needs measuring is in [reference/measurements.md](reference/measurements.md).

## Printing

- **Material:** ASA, about 1,055 g plus supports. PLA and PETG will soften under the hood.
- **Plates:** four, in `print/`. The two halves are 254 mm wide on a 256 mm bed, so turn the brim off for them.
- **Look closely in the slicer** at the front half where the inlet mouth meets the window. One sliver there thins to a knife edge.

`cad/oem-airbox.step` and `.stl` are the whole assembly with stand-ins for the filter, sensor and hardware. They are for reference, not printing. `cad/part-*.stl` are the printed parts, laid flat.

Assembly steps are in `source/build_it.tab.txt`, which opens in Claude's 3D Builds.

## Cautions

- The seam, arm joint and sensor socket are on the engine side of the filter. A bad glue joint there lets in unfiltered air, and loose print debris goes to the engine.
- Strength, heat, vibration and intake backfire are untested. ASA is not flame retardant.

Have someone qualified check it before running it on a car.
