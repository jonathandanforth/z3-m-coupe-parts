# Trim parts

110 current parts: cargo area and tailgate trim, tire repair kit, tool and jack trays with tools, clips, caps, column covers, cabin air outlet, side gills, sill strip and more.

**Status:** draft 5.8, **modeled from photos, not printed and not test fitted.** Do not print a part to fit a car without checking the sizes first.

**For show only, never print or use a copy:** the tow eye (`tool_tow_eye`), the tie-down eyes (`tie_down_*`) and the other tools.

New since 5.0: the cargo area and the tailgate, drawn from the owner's photos. Parts lie within about 1 to 3 mm of the photo lines; depths are often estimated. 19 older shapes are marked "superseded" in `parts.csv`, with the part to use instead.

![Side fender gill, front and back](images/side-gill.jpg)

The steering column covers were solved again in 5.8 from photos of two cars: edges, windows and lock hole within about 2 mm. Inside, wall thickness and catches are estimated. The ignition lock in [interior](../interior/) 13.11 does not fit them yet: it has to go up 9 mm and forward 5 mm.

The side fender gills were solved again in 5.6 from two photos with a ruler and six photos of a car: edges within about 1 to 2 mm, blade feet and the floor of the hollow about 4 to 6 mm, wall thickness estimated. The [car model](../m-coupe-master/stage-2027-01-01-tunnel-and-gills/) still holds the 5.4 shape.

![Steering column covers](images/steering-column-covers.jpg)

The steering column covers are redrawn in 5.5 from six photos, about 1 to 2 mm. The [interior](../interior/) has the same pair. In the car the whole column sits about 25 mm higher than in these files, see [cabin height](../m-coupe-master/stage-2027-01-01-cabin-height/).

Axes are the [car model](../m-coupe-master/)'s: millimeters, zero on the ground at the centerline under the front axle, +Y to the rear, +Z up, +X to the car's left. Every file is already in its place on the car.

## Files

- `parts.csv`: every part, with side, color, material, source and whether it is detailed or approximate
- `cad/`: STL and STEP, one file per part.
- `NOTES.md`: what changed in each draft, checks and open questions
- `source/`: the scripts, kept as a record. They need scans and private photos, and their paths need editing, before they run elsewhere

## How sure the sizes are

Most sizes come from photos of loose parts and from the parts they mount to. `parts.csv` and `NOTES.md` say how sure each one is. Nothing has been test printed.

BMW's badges, model lettering and label artwork are left out: the tire kit's labels are blank. Blank badges and plates mark their places.
