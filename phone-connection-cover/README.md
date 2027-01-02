# Diagnostic socket cover

Cover over the diagnostic (OBD) socket in the side of the center console. BMW's list calls it "Cover f carb connection". CARB is the California agency behind the OBD rules. An earlier version of this page took it for a phone connection, which is why the folder has that name.

**Status:** 0.13.0, ready for a first test fit. Hooks and catches placed from a photo of the back. Some heights are guesses. Not printed yet.

**Seen in the car:** marked OBD, on the passenger side of the console, over the diagnostic socket (C118 to C123 in the [photographed interior list](../catalog/photographed-interior.md)). Hooks and catches hold it, and a small strap keeps it on the car.

![Front and back](images/diagnostic-socket-cover.png)

## BMW part numbers

| Number | With spaces | Version |
|---|---|---|
| 51162497214 | 51 16 2 497 214 | black |
| 51168412639 | 51 16 8 412 639 | beige |

- **Used per car:** 1
- **Number from:** [1999 M Coupe parts diagram](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/vehicle_trim/storing_partition.html)

## Dimensions

| Size | Value | From |
|---|---|---|
| Length x width | 80.6 x 57.6 mm | `scanned`, about 1 mm |
| Places of the ribs, hooks and catches | | `measured` from a photo of the back, about 0.5 mm |
| Opening in the console and its two notches | | `measured` from a photo, about 1 mm |
| Plate | 3.8 mm thick | `estimated` |
| Ribs | 2.7 mm high | `estimated` |
| Hooks and catches | 4.3 mm high, with lips of 1.3 and 0.9 mm | `estimated` |
| Console wall that they grip | 3.0 mm | `estimated` |

Still to measure:

- [ ] Thickness of the console wall at the opening. It decides whether the hooks grip.
- [ ] Height of the hooks and catches

## Different from the original

The faces that would hang over while printing are sloped at 45 degrees. The molded numbers and maker's marks on the back are left out. The letters OBD on the front are there.

## Installation

1. Clips in last.

Order from: worked out from the parts diagram, not from a BMW procedure. Confirm at the car.

## Printing

One plate: 1 h 14 min, 20 g.

- **Settings in the print file:** black ASA, 0.16 mm layers, 4 walls, 40% gyroid, outer wall at 60 mm/s, tree supports on, 8 mm outer brim. Preheat the closed printer with the bed at 100 °C for an hour or more.
- **Direction:** standing on the short end away from the finger scoop, so the front prints clean and the hooks bend along the layers.
- The STL file is turned for printing, with 0.4 mm taken off the lowest edge so that the part has something to stand on. The STEP file is whole.
- `check_print.py` reports floating or overhanging spots, because the small fence and the strap bar on the back hang over. The print file has supports for them. In the sliced file, every spot that starts over air sits on a support or spans only a few millimeters.
- **Strength:** not tested. If a catch is too stiff, shave it with a knife before forcing it.

## Models

| Version | Model | CAD | Print file |
|---|---|---|---|
| 0.13.0 | drawn for the [interior model](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/drafts/interior) | [STEP](cad/diagnostic-socket-cover-51162497214.step), [STL](cad/diagnostic-socket-cover-51162497214.stl) | [3MF](print/diagnostic-socket-cover-51162497214-0.13.0-asa.3mf) |
