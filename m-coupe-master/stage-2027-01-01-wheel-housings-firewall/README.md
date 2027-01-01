# Rear wheel housings, firewall, dashboard and steering, 1 January 2027

**Status:** in progress, **measured in photos and scans, not printed and not test fitted.** 136 parts as STL. STEP files follow as one set with the other stages.

Axes as always: mm, zero on the ground at the center line under the front axle, +Y rearward, +Z up, +X the car's left. Parts that exist on both sides are drawn for the left unless the name ends in `_right` or covers both sides.

136 parts in `stl/`, listed with title, material and note in `parts.csv`. They replace the same names in the earlier stage folders.

## Steel behind the cargo carpets
- `wheel_house_rear`: inner rear wheel housing with its damper tower, one pressed 1.5 mm shell. Center of the tower's top plate at X 508, Y 2438, Z 662, leaning 12 degrees with the top forward. BMW's chassis sheet gives X 505, Y 2438. The shape is read from both sides of a photo of a stripped coupe with a matched camera; edges lie within about 8 mm. The front half is hidden in every photo and is drawn as the mirror of the rear half.
- `rear_side_panel_inner` now stands 26 mm inside the painted skin; it was 13 cm too far inboard. Its square opening is estimated from a parts drawing.
- `f_pillar_c_foot`, `f_trunk_side_floor`, `fender_bracket_rear`: new or moved to match. The soundproofing foam and its skin are trimmed to the new housing.
- Rear dampers: lower eye unchanged, eye to mount 418.7 mm, body 80 mm shorter than before, because the old body could not fit under the tower. Dust cap and mount nuts are new.

## Firewall and engine bay
- `firewall`: engine bay draft 4.6.7's clean 2.4 mm sheet. The opening for the steering column sits on the column's own line (X 305, Y 592, Z 546). The outer ends and the outer top edge are carried on to the fender side walls and the cowl.
- Holders, plug brackets, insulation, cowl panel and pads are fitted to that sheet.

## Dashboard, steering wheel and column
- The `dash_` parts are draft 8, seventh stage, at the corrected height in the car (25 to 34 mm higher than in the dashboard's own files).
- Steering wheel, column, switches and ignition lock are interior draft 13.11, moved as one piece by (-10.8, 0, +25) mm. Column covers and key are trim draft 5.7.
- Left out: the wheel's badge and color plate and the airbag cover.
- Open: three spring nuts of the driver's cover stand free; the steering shaft and the rack's pinion do not line up yet.

## Cargo floor and tailgate
- Tool tray, jack tray, battery box, its cover and the floor brackets follow photos of the open cargo floor. Cover strips and rubber of the rear wiper follow a close photo; the painted corner of the rear fenders is smoothed there by up to 0.4 mm.

## Accuracy
Wheel housings 8 mm, soundproofing 6 mm, firewall about 5 mm, dashboard about 5 mm, tailgate edges 1 to 2 mm. Nothing here was measured on the car with calipers. Damper, steering, airbag and belt parts are for reference only: don't make them for a car.

Every part here already stands in its final place: don't add the values of [moved-parts.csv](../stage-2027-01-01-cabin-height/moved-parts.csv) to it.
