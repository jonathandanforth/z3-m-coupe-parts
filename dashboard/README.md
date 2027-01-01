# Dashboard

The dashboard as 149 parts, front, back and behind: covers, vents, ducts, gauges, heater box and controls, glove box, switches.

**Status:** draft 7.2, **not measured.** Do not print this to fit a car without checking the sizes first.

![Gauges](images/gauges.png)
![Behind the dash](images/behind-dash.png)
![From below](images/underside.png)

Axes are the [car model](../m-coupe-master/)'s: millimeters, zero on the ground at the centerline under the front axle, +Y to the rear, +Z up, +X to the car's left. Every file is already in its place on the car.

A cleaner version is growing in [draft-8](draft-8/). Its skin, the steel, control units, heater and wiring behind it are in.

## Files

- `parts.csv`: every part, with side, color, material, source and whether it is detailed or approximate
- `cad/`: STL and STEP, one file per part. 4 files have no STEP here because it is too large or was never made; use the STL.
- `NOTES.md`: what changed in each draft, checks and open questions
- `source/`: the scripts, kept as a record. They need scans and private photos, and their paths need editing, before they run elsewhere

## How sure the sizes are

- Front: about 4 mm on the raised pad and 1 to 4 mm at the center stack against photos matched with solved cameras. Vents within about 1 cm.
- The height of the driver's end is open: one scan puts it up to 25 mm higher than the photos do.
- Heater box, ducts and cables behind the dash are approximate.
- Airbag units are plain outer shapes with nothing inside.

The pictures are older than the files. Load it with interior draft 12 and engine bay 4.6 or later.

BMW's badges, model lettering and label texts are left out. Blank badges and plates mark their places.
