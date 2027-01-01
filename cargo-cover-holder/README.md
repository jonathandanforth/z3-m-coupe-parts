# Cargo cover holder

The two hooks near the hatch that hold the end of the cargo cover's cross bar. BMW 51478400115 / 51478401697 left, 51478400116 / 51478401698 right.

**Status:** draft 1, **not measured.** Do not print this to fit a car without checking the sizes first.

![Scan and model](images/scan-vs-model.jpg)

Axes are the [car model](../m-coupe-master/)'s: millimeters, zero on the ground at the centerline under the front axle, +Y to the rear, +Z up, +X to the car's left. Every file is already in its place on the car.

## Files

- `parts.csv`: every part, with side, color, material, source and whether it is detailed or approximate
- `cad/`: STL and STEP, one file per part.
- `NOTES.md`: what changed in each draft, checks and open questions
- `source/`: the scripts, kept as a record. They need scans and private photos, and their paths need editing, before they run elsewhere

## How sure the sizes are

- The shape follows three scans of a right-hand original: about 0.5 mm typical, 2 to 3 mm in places. The left one is its mirror image.
- Rebuilt, because it was broken off: the disc under the screw head, 3 mm thick with a 6 mm hole. Both are estimates.
- Before printing, measure the screw hole, the disc, the distance between the two pins (55 mm here) and their thickness (6.5 mm at the base, 5.6 mm at the tip).
- The place in the car is not settled: the photos differ by about 6 cm.
