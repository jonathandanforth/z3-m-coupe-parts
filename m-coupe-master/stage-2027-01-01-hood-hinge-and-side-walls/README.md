# Hood hinge, side walls, floor trim and doors, 1 January 2027

**Status:** in progress, **measured in photos and scans, not printed and not test fitted.** 60 parts as STL. STEP files follow as one set with the other stages.

Axes as always: mm, zero on the ground at the center line under the front axle, +Y rearward, +Z up, +X the car's left. Parts that exist on both sides are drawn for the left unless the name ends in `_right`.

The parts in `stl/` are listed with title, material and note in `parts.csv`. They replace the same names in the earlier stage folders. Exact CAD files (STEP) for all stages follow as one set.

## Hood hinge and gas strut (new)
- Solved from five photos of open hoods with matched cameras. The model's hood opened 48 degrees before; the real hinge opens it to 62.
- Four-bar linkage, left side, as (Y, Z): pivots on the body (492.4, 694.9) and (641.4, 685.8); pivots on the hood, hood closed, (710, 730.4) and (776.1, 706.8). Front arm 221 mm, rear arm 136 mm between pivots.
- The linkage stands close to a dead point when the hood is closed: the first degrees of hood movement take a large turn of the arms. Drive it by the rear arm (94.8 degrees of turn), not by the hood.
- Gas strut: foot ball (355, 643), hood ball (610.3, 698.1); 261 mm between ball centers closed, 360 mm open.
- `f_hinge_plate` carries the stop the front arm lands on at 62 degrees.
- The side gill is fixed to the hood's flank and lifts with it. The fender flange under it stays on the car.
- Swung in the whole car at eight angles: nothing touches from 1 to 62 degrees.

## Side wall of the hood's inner panel (new)
- `f_hood_inner_side` is the inner wall behind the gill, with the seat for the hinge, a wavy lower edge and two holes read from a photo. `f_hood_side_seal` sits on its lower edge. Both end short of the path of the door's front edge.

## Steel around the strut towers
- `fender_side_wall`, `fender_side_wall_right`, `rear_inner_fender` (left, right) and the outer ends of `firewall` are redrawn from two photos at different angles, about 5 mm.
- `f_strut_foot_bracket` holds the gas strut's ball pin, about 6 mm.
- `f_fender_top_flange`, `f_fender_ledge`, `f_fender_bolts`, `f_fender_lower_bracket`: the flange of the front side panel under the hood edge, read from photos of a removed panel. `f_flange_number_plate` is left blank on purpose.

## Doors
- Door insides are draft 2.2, with the hinge line through (772, 853, 441), nearly upright. The doors swing 0 to 68 degrees with nothing touching.
- `door_hinge_post_half` is shortened at the top and bolted to the side wall of the post instead: the hood hinge needs the room. Its fixing is hidden in every photo, so this is an assumption.

## Floor, sills and trim
- Floor carpets, mats, kick panels, sill trim, footwell net and the pillar trim are the interior's drafts 13.4 to 13.6, moved to the corrected cabin height and cut clear of their neighbors.
- `f_sill_cover` is redrawn from photos through the open doors.

## Accuracy
Hinge pivots about 5 mm, side walls about 5 mm, flank edge about 5 mm, arm lengths about 3 mm. Nothing here was measured on the car with calipers. Hinges, gas strut and hood lock are for reference only: don't make them for a car.

Hinges, gas strut, door check, latch and seat rail parts are for show only: never print or use a copy. Every part here already stands in its final place: don't add the values of [moved-parts.csv](../stage-2027-01-01-cabin-height/moved-parts.csv) to it.

Parts that were redrawn after this, such as the tailgate sill trim, door post, striker, door insides, dashboard, seats and floor, are in [tailgate, door post and cabin](../stage-2027-01-01-tailgate-doorpost-cabin/) and no longer here.

Parts that were redrawn in the next stage, such as the rear wheel housings, firewall, dashboard, steering column and wheel, and cargo trays, are in [wheel housings and firewall](../stage-2027-01-01-wheel-housings-firewall/) and no longer here.
