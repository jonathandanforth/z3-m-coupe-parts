# Engine bay

847 parts of the 1999 M Coupe engine bay (US S52): sheet metal, engine inside and out, both airboxes, wiring, hoses, cooling, wipers and heater blower.

**Status:** draft 4.6.5, **not measured.** Do not print this to fit a car without checking the sizes first. Engine mounts and their arms carry the engine: for show only, never print or use a copy.

![With the growl airbox](images/growl-airbox.jpg)
![With the stock airbox, engine covers off](images/stock-airbox.jpg)
![Stock airbox](images/stock-airbox-close.jpg)
![Engine from the front](images/engine-front.jpg)
![Inside of the engine](images/engine-inside.jpg)
![Exhaust side: manifolds, and cylinder 1 cut open before and after](images/exhaust-side.jpg)
![Cylinder head and valve cover, before and after](images/head-and-valve-cover.jpg)
![Head from below, intake manifold and cowl cover, before and after](images/head-underside-intake-cowl.jpg)
![Right inner fender and front panel, before and after](images/inner-fenders.jpg)
![Engine mount arms, before and after](images/engine-mount-arms.jpg)
![From below](images/from-below-front.jpg)
![Heater blower, open](images/blower-open.jpg)
![Wiper motor and linkage](images/wiper-motor-and-linkage.jpg)

Axes are the [car model](../m-coupe-master/)'s: millimeters, zero on the ground at the centerline under the front axle, +Y to the rear, +Z up, +X to the car's left. Every file is already in its place on the car.

## Files

- `parts.csv`: every part, with side, color, material, source and whether it is detailed or approximate
- `cad/`: STL and STEP, one file per part. 310 files have no STEP here because it is too large or was never made; use the STL.
- `NOTES.md`: what changed in each draft, checks and open questions
- `source/`: the scripts, kept as a record. They need scans and private photos, and their paths need editing, before they run elsewhere

## How sure the sizes are

- Nine photos of a like 1999 car were matched with a camera each, and the model was laid over them. The median distance is 3 to 6 mm. The table is in [overlay-check](../overlay-check/).
- The bay's place and tilt follow those photos, because the phone scan stretches about 2.5 percent along the car there.
- Exhaust ports, flanges and studs: about 1 mm, from photos of bare heads and of the manifolds. Manifold tubes: 1 to 2 mm. How far the front outlet stands from the block: about 8 mm either way. Wall thicknesses are estimates.
- Cylinder head: bolt places and deck about 1 mm, its sides and top about 2 mm. Valve cover: 2 to 3 mm. Both from photos of bare parts with matched cameras. Water passages and the inside of the valve cover are estimates.
- Inner fenders and front panel: about 4 mm on the left, from two photos with the fender off. The right side is the left one mirrored, without a photo. Sheet thickness is drawn as 3 mm, an estimate.
- Where the whole engine sits in the car is open: photos from above put it about 12 mm higher and 10 mm further back than here, a photo from below disagrees. It was checked again and not moved. The gap between fan blades and shroud would settle it.
- No photo or scan shows the back of the engine, the undersides of the intake and engine covers, or the inside of the relay box. They come from BMW's parts drawings and what they mount to.
- Nothing has been printed or strength tested.

## Placing it

The car model moves this whole set down 10 mm. Show one airbox at a time: `parts.csv` has the option groups.

BMW's badges, model lettering and label texts are left out. Blank badges and plates mark their places.
