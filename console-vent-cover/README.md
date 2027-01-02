# Console side grille

Small slotted cover on the side of the center console.

**Status:** 0.13.0, ready for a first test fit. The face and the slots are measured from a photo. The clips behind it are guesses. Not printed yet.

**Seen in the car:** in front of the warning chime on the driver side (C10 in the [photographed interior list](../catalog/photographed-interior.md)).

![Front and back](images/console-grille.png)

## BMW part numbers

| Number | With spaces | Version |
|---|---|---|
| 51168398996 | 51 16 8 398 996 | black |
| 51168398997 | 51 16 8 398 997 | beige |

- **Used per car:** 1
- **Number from:** [1999 M Coupe parts diagram](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/vehicle_trim/storing_partition.html)

## Dimensions

| Size | Value | From |
|---|---|---|
| Face | 56.3 x 33.3 mm | `measured` from a photo, about 0.5 mm |
| Two open slots | 51 x 3.6 mm | `measured` the same way |
| Two shallow slots, open only in the middle | 45.5 x 3.6 mm | `measured` the same way |
| Collar behind the face, 7.5 mm deep in all | | `estimated` |
| Hooks on the two short sides | 1.3 mm | `estimated` |
| Console wall that they grip | 3.3 mm | `estimated` |

Still to measure:

- [ ] The back of the original. One photo with a ruler in it settles the collar and the hooks.

## Installation

1. Clips in from outside.

Order from: worked out from the parts diagram, not from a BMW procedure. Confirm at the car.

## Printing

One plate: 21 min, 3 g. No supports.

- **Settings in the print file:** black ASA, 0.16 mm layers, 4 walls, 40% gyroid, outer wall at 60 mm/s, no supports, 5 mm outer brim. Preheat the closed printer with the bed at 100 °C for an hour or more.
- **Direction:** face down, so the front takes the texture of the plate.
- `check_print.py` reports the underside of the two hooks. It is a ledge less than 1 mm deep, which prints without a support.
- The STL file is turned for printing. The STEP file sits where the part sits in the car.
- **Strength:** not tested. The layers run across the hooks, so they can snap. Shave a hook that is too stiff before you force it.

## Models

| Version | Model | CAD | Print file |
|---|---|---|---|
| 0.13.0 | drawn for the [interior model](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/drafts/interior) | [STEP](cad/console-grille-51168398996.step), [STL](cad/console-grille-51168398996.stl) | [3MF](print/console-grille-51168398996-0.13.0-test-fit-asa.3mf) |
