# Growl airbox

> **In progress. Not printed, not fitted, not run.**

A sealed replacement airbox for the M Coupe with the US S52 engine, meant to make a deeper, louder intake note. It uses the car's own mounts and stock MAF, and can be swapped for the stock box at any time.

![Overview](images/overview.png)

Air goes from the car's short funnel into the horn, through a swappable inner runner, to a cone filter, then through the outlet to the MAF. The yellow tab, rubber dome, funnel and MAF in the picture are stand-ins for parts on the car.

## Before printing

1. Try the two cheap sound tests in [sound-notes.md](reference/sound-notes.md). The change from stock may be small.
2. Finish the list in [measurements.md](reference/measurements.md).
3. Check hood clearance with clay. The hood was never scanned, so the lid height is an assumption.
4. Print only the leg and bracket, and try them on the car.

## Printing

- **Material:** ASA. PLA and PETG will soften under the hood.
- **Settings:** 4 walls, 30% infill, stored in the 3MF files
- **Supports:** needed for the round openings
- **Amount:** about 1.03 kg, plus supports
- **Bed:** 256 mm. The tub nearly fills it.

`print/` holds the parts laid out on four plates. `cad/` has a STEP and STL of each printed part, and an STL of the whole assembly. There is no STEP of the whole assembly yet.

Fasteners, seal cord, coupler and assembly steps are in the Build it tab, `source/build_it.tab.txt`, which opens in Claude's 3D Builds.

## Clearances

From the bay scan, good to about 3-5 mm, with the car parked and the engine off.

| Where | Gap |
|---|---|
| Lid and tub to nearby parts | about 8 mm |
| Tub to wheel arch | about 10 mm |
| Tub to alternator | over 12 mm |
| Horn to the car's funnel | 3-4 mm, so it could touch when the engine moves |

## Known weak spots

- The outlet bends about 33° just before the MAF. The stock one bends too, but it also has a large flare that this one has no room for. Watch for a warning light or odd fuel trims.
- The filter is small for peak power.
- The horn has no screw on its lower fender side and relies on silicone there.
- Strength, heat, vibration and intake backfire are untested. ASA is not flame retardant.

Have someone qualified check it before running it on a car.
