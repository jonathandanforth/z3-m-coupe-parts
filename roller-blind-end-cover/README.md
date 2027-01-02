# Luggage cover end cover

End cover of the roller blind cassette.

**Status:** 5.4.0, ready for a first test fit. Drawn from a broken right cover with calipers and a scan. Not printed yet. The left one is the mirror image of the right, not measured itself.

![Right end cover, four views](images/end-cover-right.png)

## BMW part numbers

| Number | With spaces | Version |
|---|---|---|
| 51478400135 | 51 47 8 400 135 | left |
| 51478400136 | 51 47 8 400 136 | right |
| 51478401703 | 51 47 8 401 703 | left, beige 2 |
| 51478401704 | 51 47 8 401 704 | right, beige 2 |

- **Used per car:** 1 per side
- **Number from:** [1999 M Coupe parts diagram](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/vehicle_trim/roller_screen_load_area_roller_net.html)

## Dimensions

| Size | Value | From |
|---|---|---|
| Overall, in its own axes | about 98 x 165 x 85 mm | `scanned`, five broken pieces put back together. 1 to 2 mm |
| Skin thickness | 2.54 mm | `measured` |
| Gap in the clip pockets | 8.90 mm on the real part, 9.1 drawn | `measured` |
| Pocket walls | 1.41 mm on the real part, 3.0 drawn | `measured`, then made thicker |
| Direction of the ribs | 23.6 degrees off the skin | `measured` from two photos |
| Rib heights | 6 to 13 mm | `estimated` from the scan |
| Tip of the tab, rear wall of the rear pocket | | `estimated`, both are broken off on the real part |
| Ramp that the clip hooks behind | about 2 mm | `estimated` |

Still to measure:

- [ ] The left cover, if yours is whole
- [ ] The tab's tip on a whole cover

## Different from the original

The clip pockets are what breaks, so their walls are about twice as thick, the long ribs are 2.2 mm, and the roots are rounded. The molded lettering is left out.

## Installation

1. Fits last. It unclips upward to reach the cassette nuts.

Order from: BMW repair instruction 51 47 (roller blind) ([M Coupe repair instructions](https://workshop-manuals.com/bmw/3_series_e36/m_coupe_s52_coupe/2_repair_instructions/51__body_equipment_(coupe)/)). Confirm at the car.

## Printing

1. **Print plate 1 first.** It is a 15 g piece of the right cover with both clip pockets, and a notch that points to the front of the car. Push it onto the two spring clips of the roller case.
2. If it clips on and holds, print plate 2 (right) and plate 3 (left).

| Plate | Time | Plastic |
|---|---|---|
| 1, fit test | 1 h 24 min | 15 g |
| 2, right | 3 h 55 min | 56 g |
| 3, left | 3 h 55 min | 56 g |

- **Settings in the print file:** black ASA, 0.16 mm layers, 4 walls, 40% gyroid, outer wall at 60 mm/s, tree supports on, 8 mm outer brim. Preheat the closed printer with the bed at 100 °C for an hour or more.
- **Direction:** standing on the front edge, so the layers run along the pocket walls and the clips don't pull the layers apart.
- The STL files are turned for printing, with 0.6 mm taken off the lowest edge so that the part has something to stand on. The STEP files are whole.
- `check_print.py` reports floating or overhanging spots, because the ends and the pockets hang over. The print file has supports for them. In the sliced file, every spot that starts over air sits on a support or spans only a few millimeters.
- **Strength:** not tested.

## Models

| Version | Model | CAD | Print file |
|---|---|---|---|
| 5.4.0, right and left | [source of 5.3](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/drafts/cargo-cover-case) on `dev/drafts` | [right](cad/end-cover-right-51478400136.step), [left](cad/end-cover-left-51478400135.step), [fit test](cad/end-cover-fit-test-51478400135-51478400136.step), STL beside them | [3MF](print/cargo-cover-end-covers-51478400135-51478400136-5.4.0-asa.3mf) |
