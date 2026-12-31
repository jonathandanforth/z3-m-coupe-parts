# Finding the right sizes

Almost no sizes are published for these parts, so most work is reading them out of photos and scans. This page is what worked and what went wrong.

## Which source to trust

| Source | Good for | Watch out |
|---|---|---|
| Calipers on the part | pins, pegs, clip gaps, walls, latches | |
| Printed fit frame | overall length, corners, hinge and latch positions | make it at the final size, not an earlier one |
| Photo with a ruler or the [sizing sheet](part-sizing-sheet.pdf) | outlines, hole spacing | parts above the paper look bigger, see below |
| BMW's published sizes | widths, gaps, chassis points | [reference-sizes.md](reference-sizes.md) |
| A neighboring part that is already right | scale when nothing else gives it | check that the neighbor was measured, not guessed |
| Photo with a solved camera | position in the car, shape | needs points spread in depth |
| Phone scan | overall size and layout | 1 to 3% off, bends, fills narrow gaps |
| Eye | nothing | the console lid was guessed at 210 mm, scanned at 229 and is 226.4 |

When two sources disagree by more than their error, write both down. Don't average them.

## Photographing a loose part

- Print the [sizing sheet](part-sizing-sheet.pdf) at 100%. Lay the part on the grid and shoot straight down, from as far away as the phone can zoom.
- The square markers are ArUco `DICT_4X4_50`, 18 mm wide, numbered clockwise from the top left: 0 to 3 on page 1, 4 to 7 on page 2. Their outer corners are 4 mm in from the edges of the 250 x 180 mm grid. Fit a homography to the marker corners and read sizes in millimeters.
- A face that sits above the paper reads too large, by about its height divided by the camera distance. Ask for the thickness.
- For a replica, photograph the **original part**, not only the place it goes. The console lid's latch is a few millimeters off because only the console was scanned.
- A long number in a photo or scan file name is often the BMW part number: 51478399648 is 51 47 8 399 648. The number molded into a part can differ from the order number.

## Phone scans

- **Find each scan's own scale.** Compare something of known size in it: a license plate (304.8 mm wide in the US), a wheel bolt circle (120 mm), hole spacing, strut towers (981 mm). Scale can even change within one scan.
- Files are usually in meters, in the scanner's own axes.
- **To line a scan up with a model,** fit it to the outer skin of the painted panels only. If the inner faces are in the fit, it settles on them and lands centimeters off.
- **Red and clear plastic reads too deep.** The laser looks through taillights by 7 to 15 mm.
- Narrow valleys are filled in and thin edges are smeared or missing. The edge of a bumper or sill from a walk-round scan is not reliable, and neither is any height above the ground.
- Take large, gentle shapes from it. Never copy its surface: smooth out waves shorter than about 280 mm on body panels.
- View the scan **with its photo texture, straight on**. The texture often shows edges that the mesh lost.

## Matching the camera to a photo

This is the most useful check there is. It means finding where the camera stood, then drawing the model over the photo. Most of the wrong shapes in this project would have been caught by it.

```
python3 tools/match_camera.py photo.jpg points.csv --mesh part.stl neighbor.stl --out overlay.png
```

1. Pick 6 or more points whose place is **already known**, near and far from the camera. Never use the part you are checking.
2. Leave at least 2 known points out of the fit and mark them `check`. Their error is the honest one.
3. Overlay the **whole view**, not only the part you changed.
4. List every mismatch with its size in mm, and fix it or write it down.
5. Size the unknown things from the known ones.

What went wrong before:

- **A low average error can hide a slip.** One camera looked fine and put the whole cargo area 2 cm too far back. First check edges you already trust.
- **Points at one depth don't fix the distance.** One such photo slid 60 cm along the car. Another gave a 45 mm error that looked fine. Use points well apart in depth, or solve two or more photos of the same thing together.
- **Flat and round parts have two answers,** seen from above or from below. Test both.
- **Wheels are poor reference points.** Ride height differs between cars, and on a lift the wheels hang.
- **Other cars differ.** Check year, side of the steering wheel, coupe or roadster, and parts that were swapped.
- Cropped photos have their center moved, so prefer the original file.

## Before you ask someone to measure

Go through everything already in the repo first. Then ask for the few sizes that decide the fit, say what tool to use, and mark them on a picture. "Distance between the two bolt holes, calipers" is good. "Measure the bracket" is not.
