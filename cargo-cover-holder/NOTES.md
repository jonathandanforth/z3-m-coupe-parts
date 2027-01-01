# Design notes

Written while the parts were drawn, newest first. Folders and pictures named here that are not in this repository hold other people's photos and are not shared.

BMW 51 47 8 399 648 is molded on the scanned piece. It is the RIGHT (passenger side) holder that catches the end of the cargo cover's cross bar. The left is its mirror image.
BMW sells them as "support for roller blind": left 51 47 8 400 115 / 401 697, right 51 47 8 400 116 / 401 698.

- `part/` in the part's own axes. `car/` in the master car's axes, same names. `parts.csv` for the master.
- STLs carry the molded lettering (right one only). The STEP files leave it out, because with it they grow to 100 MB.
- Size: 128.6 x 60 x 88 mm in the part's axes.

## How sure
- Scale comes from the grid sheet in the scans. The skin follows the back scan to 0.5 mm for half of it and 1.8 mm for 90%. The front scans are bumpier: 0.8 mm for half, about 3 mm for 90%. Nothing was measured with calipers.
- REBUILT, broken off the real part (orange on the page): the disc at the end of the boss that the screw clamps. 3 mm thick with a 6 mm hole, for BMW's 4.8 mm screw. Both are estimates and sliders on the page.
- Estimated: wall 2.5 mm, pin ribs and thickness, the channel's wall.
- Left out: the maker's round mark on the back. The left one's molded number is not known.
- Third scan bends about 5 mm at the thin end, so that end follows the other two.

## Place in the car
Over the seam between the rear pillar trim and the side rail, rounded end to the rear. Screw at X +-577, Y 2859, Z 874. Fitted to those two trims' modeled surfaces and to one photo of another car; 1 to 2 cm.
The pillar trim has no opening behind the holder yet, so it shows through the channel's wall. It needs a cutout for the boss, the channel and the two pins.
It replaces the trim set's guessed end bracket (`trim_luggage_cover_support_left/right`) and the older stand-in `f_blind_support`, which sat at Y 2219 beside the roller.

## Measure before printing
Screw hole and thickness on the left holder if it is whole, distance between the two pins (55 mm here), pin thickness (6.5 mm at the base, 5.6 mm at the tip).

## Rebuild
source/: build1.py (surfaces), brep.py (solid), mesh.py (clean mesh), lstep.py (lettering), fit.py (place), export.py. They expect the files of source/data in the working folder and the scripts in s/.
