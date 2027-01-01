# Cargo cover roller case

The case behind the seats that the cargo cover rolls into, with its end covers, rollers, bracket and clips. The [holders](../cargo-cover-holder/) near the hatch are separate.

**Status:** end covers draft 5.4, case draft 5.3, **partly measured, and known to be wrong in places.** A later photo of an open case end shows an arched top, a hollow front lip and a wire loop that are not drawn here. Do not print the case. The end covers are redrawn for printing, but not printed or tested for strength yet.

Axes are the [car model](../m-coupe-master/)'s: millimeters, zero on the ground at the centerline under the front axle, +Y to the rear, +Z up, +X to the car's left. Every file is already in its place on the car.

## Files

- `parts.csv`: every part, with side, color, material, source and whether it is detailed or approximate
- `cad/`: STL and STEP, one file per part.
- `measurements.csv`: old size, new size, source and doubt
- `NOTES.md`: what changed in each draft, checks and open questions
- `source/`: the scripts, kept as a record. They need scans and private photos, and their paths need editing, before they run elsewhere

## How sure the sizes are

- End covers: from a broken original, by photo, scan and calipers. The tip of the tab, the height of the rear pocket and the ramp that the clip hooks behind are estimates. Pocket walls are 3.0 mm instead of 1.4.
- Case: shapes about 3 mm, sideways place about 4 mm, from photos. Rollers and hidden faces are estimates.

## Printing an end cover

Print `cargo_cover_case_end_test` first: both clip pockets of the right cover, notch to the front. ASA, 4 walls, supports on, standing on the outer front edge so that the layers run along the pocket walls. The covers need the metal case with its two clips to snap onto.
