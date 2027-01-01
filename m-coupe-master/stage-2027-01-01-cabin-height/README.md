# Cabin height and door panels, measured 1 January 2027

**Status:** in progress, **measured in photos and scans, not printed and not test fitted.** 5 parts as STL. STEP files follow as one set with the other stages.

Axes as always: mm, zero on the ground at the center line under the front axle, +Y rearward, +Z up, +X the car's left.

## What was wrong
Everything between the floor and the windshield was drawn about 5 percent too low. The floor, sills, seat rails and pedals were right.

| What | Measured | How |
|---|---|---|
| Steering wheel rim, top | 24 to 27 mm higher | four photos of the closed car, through the glass, cameras solved on the body to about 0.3 px |
| Center vent | 25 mm higher | one of those photos |
| Left side vent, light switch | 25 mm higher, 11 mm further in, 10 mm further back | phone scan of 29 December, tied to the door hinges |
| Gauge hood | 29 to 35 mm higher | three of those photos |
| Console | 15 to 18 mm higher at its middle | four open-door photos solved together |
| Tunnel top | 7 to 18 mm higher above the floor | scan of 31 December set level, about 10 mm |
| Front edge of the dash | stays | it sits 5 mm under the glass |
| Door panel | 20 mm further back at the rear, 11 at the front edge, 4 mm up (12 mm in one photo) | lock buttons of both doors through the glass, photo of the open door, front edge in the scan |
| Inner steel of the door | front wall right, 14 mm further back at the latch | scan (front), photo of the open door (latch) |
| Latch mouth | 14 mm further back, 10 mm up | photo of the open door |
| Striker screws | (690.5, 1931.6, 580.0) and (695.3, 1923.0, 540.6) | four photos, about 3 mm |

The wheel, the steering column, the gauge hood and the left end of the dash also moved 10.8 mm toward the center: two photos through the glass and the scan agree. That shift grows from nothing at X 150 to the full value at X 235 and ends at the dash's outer edge; it is zero at the glass.

## How the car model was corrected
`cabin_height.py` holds the rise as one smooth function of the place, so neighbors stay together. `field(points, kind)` gives the rise in mm:
- `d` dashboard: 25, growing to 34 above Z 870, zero at the front edge under the glass
- `w` wheel, switches, lock, covers, key: 25
- `c` console: 25 at the dash, 17 at Y 1450, fading out toward Y 1950
- `col` column tube and spindle: zero at the firewall (Y 620), full from Y 1000
- `f` carpets and steel tunnel: like the console, zero at the floor, full from Z 430, fading out between X 230 and 320

`moved-parts.csv` lists every part with its rise. The folders [interior](../../interior/) and [dashboard](../../dashboard/) still hold the parts at their old height. To place them in the car, add the values of `moved-parts.csv`, or bend long parts with `cabin_height.py`. **Already moved, load as they are:** [door-inside](../../door-inside/) since draft 2.0 and the floor and tunnel in [underbody](../../underbody/). Skip the rows marked `doors` and `underbody` in the table for those. `stl/` holds 5 large parts already moved.

## Doors
- Inner steel, welds, insulation, loom, lifter, side airbag parts: rearward 14 x (Y - 900) / 975 and up 4 x (Y - 900) / 975, zero ahead of Y 900, easing back to zero at the rear hem (Y 1903 to 1949)
- Latch, its screws, lock motor and rod, handle rod end: 14 rearward, 9.5 up
- Door panel and everything on it: rearward 11 + 9 x (Y - 904) / 930, up 4
- Striker: 12 up, 5 outward, turned 7 degrees on the post's face
- Hem, hinges, check strap, impact beam, glass guides, glass: unchanged

The striker, latch, steering and airbag parts are for show only: never print or use a copy. The console shell is moved too; take it from the [interior](../../interior/) and add its values.

Parts that were redrawn after that, such as the hood, side panel, gill, door seal, door shell, floor and floor carpets, are in [doors and gill flank](../stage-2027-01-01-doors-and-gill-flank/) and no longer here.

Parts that were redrawn last, such as the hood hinge, firewall, inner fenders, door hinges, door shell, floor, carpets and mats, are in [hood hinge and side walls](../stage-2027-01-01-hood-hinge-and-side-walls/) and no longer here.

Parts that were redrawn after this, such as the tailgate sill trim, door post, striker, door insides, dashboard, seats and floor, are in [tailgate, door post and cabin](../stage-2027-01-01-tailgate-doorpost-cabin/) and no longer here.

Parts that were redrawn in the next stage, such as the rear wheel housings, firewall, dashboard, steering column and wheel, and cargo trays, are in [wheel housings and firewall](../stage-2027-01-01-wheel-housings-firewall/) and no longer here.
