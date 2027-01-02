# Door covering

Flat, tapered snap-in cover in the door card, number 17 in the door diagram. It sits behind the tweeter cavity, between the cavity and the window glass (location confirmed by the owner). The wide end is cut off at an angle.

**Status:** 0.1.0, ready for a first test fit. Outline and tabs sized from photos on a printed grid. The spring clips are drawn from product photos. Not printed yet.

![Right door covering, four views](images/door-covering-right.png)

## BMW part numbers

| Number | With spaces | Version |
|---|---|---|
| 51418407767 | 51 41 8 407 767 | left |
| 51418407768 | 51 41 8 407 768 | right |

- **Used per car:** 1 per side
- **Number from:** [1999 M Coupe parts diagram](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/vehicle_trim/door_lining_single_parts.html)

## Dimensions

| Size | Value | From |
|---|---|---|
| Length x width | about 150 x 42 mm | `measured` from three photos on a grid sheet, about 0.5 mm |
| Plate | 1.7 mm | `measured` the same way |
| Rib on the back | 4.2 mm deep | `measured` the same way |
| Distance between the small tabs | 46.6 mm | `measured` the same way |
| Spring clips | | `estimated` from product photos, about 1 mm. They are snapped off on the measured part |

An earlier guess of 165 x 45 mm was wrong.

Still to measure:

- [ ] The clips on a whole part: height, thickness, hook
- [ ] The slots in the door trim

## How to recognize it

Checked against a loose right-hand part and [product photos of 51418407768](https://www.turnermotorsport.com/p-9692-51418407768-genuine-bmw-part/).

- **Markings on the back:** ALLIBERT INDUSTRIE, the BMW roundel, what looks like R-107-B-004, and >ABS+PC<. The BMW part number is not on it.
- **Fixing:** three small fixed tabs on the long straight edge, and three upright spring clips along the other edges. The clips snap off at the base, which leaves three small rectangular scars.
- **Side:** seen from the back with the straight edge at the bottom, the right-hand part has its wide end on the left.
- **Supply:** two sellers list it as discontinued or no longer available (December 2026).

## Installation

1. Order is to be confirmed at the car.

Order from: no procedure was found.

## Printing

Both sides are on one plate: 2 h 59 min, 27 g.

- **Settings in the print file:** black ASA, 0.16 mm layers, 4 walls, 40% gyroid, outer wall at 60 mm/s, tree supports on, 8 mm outer brim. Preheat the closed printer with the bed at 100 °C for an hour or more.
- **Direction:** standing on edge, so the spring clips bend along the layers. Lying flat, they would snap between two layers like the originals.
- The STL files are turned for printing, with 0.4 mm taken off the lowest edge so that the part has something to stand on. The STEP files are whole.
- `check_print.py` reports floating or overhanging spots, because the clips, the tabs and the rib stick out sideways. The print file has supports for them. In the sliced file, every spot that starts over air sits on a support or spans only a few millimeters.
- **Strength:** not tested. If a clip is too stiff, shave it with a knife before forcing it.

## Models

| Version | Model | CAD | Print file |
|---|---|---|---|
| 0.1.0, left and right | drawn for the [interior model](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/drafts/interior) | [left](cad/door-covering-left-51418407767.step), [right](cad/door-covering-right-51418407768.step), STL beside them | [3MF](print/door-coverings-51418407767-51418407768-0.1.0-asa.3mf) |

The right one is the left one mirrored, without the maker's marks.
