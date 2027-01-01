# Lights

177 parts for all six kinds of lamp: headlights, taillights, side markers, side turn signals, plate lights and the high brake light, inside and out.

**Status:** headlights draft 3.2, taillights draft 3.1, small lamps draft 1.1, high brake light draft 1, **not measured.** Do not print this to fit a car without checking the sizes first. These are not approved road lamps.

![Headlight](images/headlight-front.jpg)
![Headlight from above](images/headlight-top.jpg)
![Back of the headlight](images/headlight-back-left.jpg)
![Taillight](images/taillight-close.jpg)
![Back of the taillight](images/taillight-back.png)
![Small lamps](images/small-lamps.jpg)

Axes are the [car model](../m-coupe-master/)'s: millimeters, zero on the ground at the centerline under the front axle, +Y to the rear, +Z up, +X to the car's left. Every file is already in its place on the car.

## Files

- `parts.csv`: every part, with side, color, material, source and whether it is detailed or approximate
- `cad/`: STL and STEP, one file per part. 129 files have no STEP here because it is too large or was never made; use the STL.
- `NOTES.md`: what changed in each draft, checks and open questions
- `source/`: the scripts, kept as a record. They need scans and private photos, and their paths need editing, before they run elsewhere

## How sure the sizes are

- Outlines 1 to 3 mm, taillight depth about 5 mm, back of the headlight 5 to 10 mm
- Insides, wall thicknesses, sockets, wires and hidden mounts are approximate
- Everything mirrors except the low beam lens, whose pattern faces the same way on both sides

Approval marks (DOT, SAE, E) and maker's marks are left out on purpose. A copy must not carry them.
