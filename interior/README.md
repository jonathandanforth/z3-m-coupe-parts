# Interior

The cabin as 414 parts: console, seats, door trim, steering wheel, pedals, carpets, headliner and what sits behind the trim. The [dashboard](../dashboard/) and the [insides of the doors](../door-inside/) are separate.

**Status:** draft 13.1. The center console is measured to about 1 to 3 mm in photos and scans; the rest is **not measured.** Nothing was printed or test fitted. Do not print this to fit a car without checking the sizes first.

![Cabin, draft 8](images/cabin.jpg)
![Door triangle in its carrier, and the shift lever, draft 9](images/door-triangle-and-shift-lever.png)

Axes are the [car model](../m-coupe-master/)'s: millimeters, zero on the ground at the centerline under the front axle, +Y to the rear, +Z up, +X to the car's left. Every file is already in its place on the car.

The center console is new in draft 13: drawn from one taken out of the car, with its gauges, switches, plugs, wires and screws. [draft-13](draft-13/) has its own list, the wire table and the scripts.

**For show only, never print or use a copy:** seat belts, airbags, steering, pedals, handbrake, shifter and locks.

## Files

- `parts.csv`: every part, with side, color, material, source and whether it is detailed or approximate
- `cad/`: STL and STEP, one file per part. No STEP for `door_panel_main`: too large, use the STL.
- `print/`: older STL drafts of nine console parts (draft 12), turned for printing. Not measured with calipers and not test printed. Draft 13 shows that several had the wrong shape: don't print them
- `NOTES.md`: what changed in each draft, checks and open questions
- `source/`: the scripts, kept as a record. They need scans and private photos, and their paths need editing, before they run elsewhere

## How sure the sizes are

- Center console: outlines 1 to 2 mm, front walls and rear opening about 3 mm, about 3 mm in its place in the car
- Shift knob: outlines within 0.5 mm, from photos on a printed sizing sheet and caliper readings
- Door trim: outlines 5 to 8 mm, depths about 1 cm
- Seats, steering wheel, pedals and carpets: 1 to 2 cm in place
- Airbag units are plain outer shapes with nothing inside

The pictures are older than the files.

BMW's badges, model lettering and label texts are left out. Blank badges and plates mark their places.
