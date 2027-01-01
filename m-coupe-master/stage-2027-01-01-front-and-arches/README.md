# Master model, stage of 1 January 2027: hood, fender sides and wheel arches from photos

**Status:** in progress, **modeled from photos, not printed and not test fitted.** 41 parts. STEP files follow with the finished stage.

Stock parts in `stl/`, car coordinates in mm (zero on the ground under the front axle, +Y rearward, +Z up, +X the car's left). `parts.csv` lists them. They replace the parts of the same name in earlier stages.

- **Hood**: 23,000 outline points from 41 photos of one yellow 1999 car, each with its solved camera. Before, 44 percent of the points lay within 2 mm of the model, now 80 percent, half of them within 0.7 mm. The inner slopes of the fender tops came down 5 to 10 mm. The step between hood center and fender is as crisp as in the photos: about 8 mm down within 5 mm.
- **Side panel behind the front wheel, side vent, door edge**: redrawn as smooth surfaces through three measured lines: wheel arch edge (17 photos), seam under the side vent (one photo with the hood open) and door gap (21 photos). A photo of a second car, a silver one, agrees with these lines within 0.3 mm.
- **Wheel arches, front and rear**: edge radius and width for every 4 degrees, about 0.5 mm.
- Parts fixed to those panels moved with them: wheel arch liners, hood inner panel, hood lining, hinge plates and struts, side signal, side marker, bumper supports, sill ends.
- All measured points: [outside-edges.csv](../../overlay-check/measurements/outside-edges.csv). What was wrong before and what is still open: [outside.csv](../../overlay-check/views/outside.csv).

Left and right: a part listed once as a left part is mirrored at X = 0 for the right side, except where a `_right` file exists.

Estimates: the inner hood panel and everything behind the painted surfaces; metal thickness. The top of each wheel arch (84 to 92 degrees) gives the radius but not the width.

Badges and the print of the hood labels are left off. Struts, hinges and bumper supports are for show only: never print or use a copy.

Parts that were redrawn later the same night, such as the cowl and tailgate opening, are in [tunnel and gills](../stage-2027-01-01-tunnel-and-gills/) and no longer here.

Parts that were moved with the cabin later the same night, such as the striker, are in [cabin height](../stage-2027-01-01-cabin-height/) and no longer here.

Parts that were redrawn after that, such as the hood, side panel, gill, door seal, door shell, floor and floor carpets, are in [doors and gill flank](../stage-2027-01-01-doors-and-gill-flank/) and no longer here.

Parts that were redrawn last, such as the hood hinge, firewall, inner fenders, door hinges, door shell, floor, carpets and mats, are in [hood hinge and side walls](../stage-2027-01-01-hood-hinge-and-side-walls/) and no longer here.

Parts that were redrawn after this, such as the tailgate sill trim, door post, striker, door insides, dashboard, seats and floor, are in [tailgate, door post and cabin](../stage-2027-01-01-tailgate-doorpost-cabin/) and no longer here.

Parts that were redrawn in the next stage, such as the rear wheel housings, firewall, dashboard, steering column and wheel, and cargo trays, are in [wheel housings and firewall](../stage-2027-01-01-wheel-housings-firewall/) and no longer here.
