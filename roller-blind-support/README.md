# Roller blind support

Holder at the trunk side that carries the end of the luggage cover.

**Status:** 0.1.0, ready for a first test fit. Drawn from scans of a right holder whose screw disc is broken off. Not measured with calipers, not printed yet. The left one is the mirror image.

![Right holder, four views](images/cargo-cover-holder-right.png)

## BMW part numbers

| Number | With spaces | Version |
|---|---|---|
| 51478400115 | 51 47 8 400 115 | left, black |
| 51478400116 | 51 47 8 400 116 | right, black |
| 51478401697 | 51 47 8 401 697 | left, beige |
| 51478401698 | 51 47 8 401 698 | right, beige |

- **Used per car:** 1 per side
- **Number from:** [1999 M Coupe parts diagram](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/vehicle_trim/lateral_trim_panel.html)

## Dimensions

| Size | Value | From |
|---|---|---|
| Overall | 128.6 x 60 x 88 mm | `scanned` on a grid sheet |
| Outer skin | | `scanned`. Half of it within 0.5 mm of the scan, 90% within 1.8 |
| Distance between the two pins | 55 mm | `scanned` |
| Pins | 6.5 mm at the root, 5.6 at the tip | `scanned` |
| Disc that the screw clamps | 3 mm thick, 6 mm hole | `estimated`. It is what breaks off, so it was missing. The screw is 4.8 x 19 mm (`catalog`) |
| Wall | 2.5 mm | `estimated` |

Still to measure, on a holder that is whole:

- [ ] Thickness of the screw disc, and its hole
- [ ] Distance between the two pins, and their thickness

## Installation

1. Install the [rear luggage railing (upper side trim)](../rear-luggage-railing/) first. The support and its screw go on top of it.

Order from: BMW repair instruction 51 47 155 ([M Coupe repair instructions](https://workshop-manuals.com/bmw/3_series_e36/m_coupe_s52_coupe/2_repair_instructions/51__body_equipment_(coupe)/)). Confirm at the car.

## Printing

| Plate | Time | Plastic |
|---|---|---|
| 1, right | 2 h 29 min | 30 g |
| 2, left | 2 h 28 min | 30 g |

- **Settings in the print file:** black ASA, 0.16 mm layers, 4 walls, 40% gyroid, outer wall at 60 mm/s, tree supports on, 8 mm outer brim. Preheat the closed printer with the bed at 100 °C for an hour or more.
- The STL files are turned for printing, with 0.6 mm taken off the lowest edge so that the part has something to stand on. The STEP files are whole.
- `check_print.py` reports floating or overhanging spots, because the two pins and the boss start in mid-air. The print file has supports for them. In the sliced file, every spot that starts over air sits on a support or spans only a few millimeters.
- **Strength:** not tested. Tighten the screw by hand, and stop when the holder sits still.

## Models

| Version | Model | CAD | Print file |
|---|---|---|---|
| 0.1.0, right and left | [source](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/drafts/cargo-cover-holder) on `dev/drafts` | [right](cad/cargo-cover-holder-right-51478400116.step), [left](cad/cargo-cover-holder-left-51478400115.step), STL beside them | [3MF](print/cargo-cover-holders-51478400115-51478400116-0.1.0-asa.3mf) |

The molded lettering is left out.
