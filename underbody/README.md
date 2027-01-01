# Underbody and wheels

296 parts: wheels, tires, brakes, hubs, suspension, gearbox, driveshaft, differential, tank, exhaust, floor, arch liners, heat shields and undertray.

**Status:** updated 1 January 2027, **mostly not measured.** For display only. Do not make brake, steering, suspension or other load-carrying parts from these files.

![Tail from below](images/tail-from-below.jpg)
![Coilovers](images/coilovers.jpg)
![1:5 wheel print](images/wheel-1to5.png)

Axes are the [car model](../m-coupe-master/)'s: millimeters, zero on the ground at the centerline under the front axle, +Y to the rear, +Z up, +X to the car's left. Every file is already in its place on the car.

## Files

- `parts.csv`: every part, with side, color, material, source and whether it is detailed or approximate
- `cad/`: STL and STEP, one file per part.
- `cad/stl-fine/`: the wheels with more triangles, for close-ups
- `arch_edge_rear.csv`, `bumper_underside_rear.csv`: edges read from a scan, in the car's axes
- `print/`: four wheels with tires and discs at 1:5 for a Bambu P1S, in PLA. Made from the older wheel shape
- `NOTES.md`: what changed in each draft, checks and open questions
- `source/`: the scripts, kept as a record. They need scans and private photos, and their paths need editing, before they run elsewhere

## How sure the sizes are

- The rear wheel, its valve and tire follow a phone scan. Wheel, tire, disc and track sizes are published figures.
- Other places come from underside photos of like cars, solved together: about 1 to 2 cm.
- Heights, thicknesses and hidden faces are estimates.

Load it with engine bay 4.6.2 or later: the front exhaust pipes start at its manifolds.

Tire lettering, wheel badges and center cap badges are left out.
