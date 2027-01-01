# Doors, door seal and the hood flank above the side gill, 1 January 2027

**Status:** in progress, **measured in photos and scans, not printed and not test fitted.** 48 parts as STL. STEP files follow as one set with the other stages.

Axes as always: mm, zero on the ground at the center line under the front axle, +Y rearward, +Z up, +X the car's left. Parts that exist on both sides are drawn for the left unless the name ends in `_right`.

48 parts in `stl/`, listed with title, material and note in `parts.csv`. They replace the same names in the earlier stage folders. Exact CAD files (STEP) for all stages follow as one set.

## Side gill and the painted panels around it
- The gill is draft 5.6 of the trim parts: body 507 x 98 mm, chrome bar 430 mm. In the car its nose is at Y 305.9, its rear edge at Y 811 to 815.4, its height Z 609.5 to 707.3.
- Nineteen side photos with solved cameras were used to find the depth of the gill. They agree best when its face lies up to 7.5 mm further out than the old hood flank allowed. In the close-up photo the black border is flush with the paint above and below it.
- The hood flank above the gill was therefore moved out: nothing at Y 312 and Y 814, up to 7.5 mm at Y 450 to 520. The side panel below the gill moved out by up to 1.6 mm.
- The hood's lower edge runs 2.4 mm above the gill.
- Checked against the photos: the nose of the gill within 1.7 mm, the gap to the door within 1 mm.

## Door opening
- `door_frame_seal` is the rubber around the door window, `f_seal_corner` its molded corner behind the glass. Both were redrawn from photos at two angles.
- The post behind the door got its trim upper and lower part, the belt guide and the height rail in their measured places.
- The glass is 3 mm shorter at its rear edge, so it closes against the new seal.
- Door insides are draft 2.0. The latch has a slot where the striker enters, and the panel, insulation and steel are cut clear of it.
- Where the seal corner meets the cap on the door they overlap on purpose: rubber that is squeezed when the door is shut.

## Other parts
Floor, tunnel insulation, tunnel carpet and floor carpets are the current ones with the cabin 25 to 17 mm higher, cut clear of the brake pipes and seat rails.

## Accuracy
Outline of the gill and the hood flank: about 2 mm. Seal corner and post trim: about 3 mm. Nothing here was measured on the car with calipers.

Hinge post, latch, latch post, striker and seat belt parts are for show only: never print or use a copy. Every part here already stands in its final place: don't add the values of [moved-parts.csv](../stage-2027-01-01-cabin-height/moved-parts.csv) to it.
