# Doors, door seal and the hood flank above the side gill, 1 January 2027

**Status:** in progress, **measured in photos and scans, not printed and not test fitted.** 25 parts as STL. STEP files follow as one set with the other stages.

Axes as always: mm, zero on the ground at the center line under the front axle, +Y rearward, +Z up, +X the car's left. Parts that exist on both sides are drawn for the left unless the name ends in `_right`.

The parts in `stl/` are listed with title, material and note in `parts.csv`. They replace the same names in the earlier stage folders. Exact CAD files (STEP) for all stages follow as one set.

## Side gill and the painted panels around it
- The gill is draft 5.6 of the trim parts: body 507 x 98 mm, chrome bar 430 mm. In the car its nose is at Y 305.9, its rear edge at Y 811 to 815.4, its height Z 609.5 to 707.3.
- Nineteen side photos with solved cameras were used to find the depth of the gill. They agree best when its face lies several millimeters further out than the old hood flank allowed. In the close-up photo the black border is flush with the paint above and below it.
- The gill keeps the true shape of the loose part (ruler photos): left over against it 0.7 mm on average, 2.5 mm at most at the upper rear end. It sits turned 3.3 degrees about its long axis.
- The hood flank above the gill was therefore moved out: nothing at its front and rear ends, up to 8.7 mm in between. The side panel below the gill moved out by up to 2.5 mm.
- The hood's lower edge runs 2.4 mm above the gill.
- Checked against the photos: the nose of the gill within 1.7 mm, the gap to the door within 1 mm.

## Door opening
- `door_frame_seal` is the rubber around the door window, `f_seal_corner` its molded corner behind the glass. Both were redrawn from photos at two angles.
- The post behind the door got its trim upper and lower part, the belt guide and the height rail in their measured places.
- The glass is 3 mm shorter at its rear edge, so it closes against the new seal.
- Door insides are draft 2.1. The latch has a slot where the striker enters, and the panel, insulation and steel are cut clear of it.
- Where the seal corner meets the cap on the door they overlap on purpose: rubber that is squeezed when the door is shut.

## Door sill strips
- The strip with the three color stripes runs from Y 992 to 1785, and its color field is centered at Y 1388. Read in three photos through the open doors with solved cameras (5 mm). It was up to 29 mm too far forward before.

## Door hinge line
**Replaced the same day:** the line now runs through (772, 853, 441), nearly upright, and the doors open to 68 degrees. See [hood hinge and side walls](../stage-2027-01-01-hood-hinge-and-side-walls/).
- The doors turn about the line through (769, 851.5, 441), leaning inward at the top by 2.3 degrees (X 759.5 at Z 680); mirrored on the right. The lower pin is measured on a close-up of a bare hinge, about 3 mm. The upper one is assumed.
- With it the door swings freely to 57 degrees. Real doors open about 68: between 57 and 68 the door skin still runs 3 to 6 mm into the rear edge of the fender.

## Hood washer nozzles
- `f_washer_nozzle` is redrawn from eight photos: 31 mm long, 18.6 mm wide, centers at X 280 left and right, Y 358.8, Z 859, with its spray ball in the rear face. The old one was 12 mm long and sat 13 mm further back.
- `hood`, `f_hood_inner` and `f_hood_mat` have the holes for its foot and hose (9.8 mm in the skin, 18 mm in the lining).

## Other parts
Floor, tunnel insulation, tunnel carpet and floor carpets are the current ones with the cabin 25 to 17 mm higher, cut clear of the brake pipes and seat rails.

## Accuracy
Outline of the gill and the hood flank: about 2 mm. Seal corner and post trim: about 3 mm. Nothing here was measured on the car with calipers.

Hinge post, latch, latch post, striker and seat belt parts are for show only: never print or use a copy. Every part here already stands in its final place: don't add the values of [moved-parts.csv](../stage-2027-01-01-cabin-height/moved-parts.csv) to it.

Parts that were redrawn last, such as the hood hinge, firewall, inner fenders, door hinges, door shell, floor, carpets and mats, are in [hood hinge and side walls](../stage-2027-01-01-hood-hinge-and-side-walls/) and no longer here.

Parts that were redrawn after this, such as the tailgate sill trim, door post, striker, door insides, dashboard, seats and floor, are in [tailgate, door post and cabin](../stage-2027-01-01-tailgate-doorpost-cabin/) and no longer here.

Parts that were redrawn in the next stage, such as the rear wheel housings, firewall, dashboard, steering column and wheel, and cargo trays, are in [wheel housings and firewall](../stage-2027-01-01-wheel-housings-firewall/) and no longer here.
