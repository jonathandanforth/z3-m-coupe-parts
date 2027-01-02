# Trunk panel locking button

Push-in knob with a toothed shank that holds the side flaps in the trunk. The slot in its head takes a coin.

**Status:** 0.1.0, ready for a first test fit. Sized from a photo of five loose ones on a printed grid. Not printed yet.

![Knob, four views](images/cargo-flap-knob.png)

![Model lines over the owner's photo](images/model-lines-on-photo.jpg)

## BMW part numbers

| Number | With spaces | Version |
|---|---|---|
| 51468401895 | 51 46 8 401 895 | black |
| 51468400411 | 51 46 8 400 411 | beige |

- **Used per car:** 6
- **Number from:** [1999 M Coupe parts diagram](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/vehicle_trim/lateral_trim_panel.html)

## Dimensions

| Size | Value | From |
|---|---|---|
| Head | 18.4 mm across, 3.2 thick | `measured` from a photo on a grid sheet, about 0.3 mm |
| Shank, below the head | 22.1 mm | `measured` the same way |
| Teeth | 8 on each side, 1.7 mm apart, 6.3 mm over the tips, 4.2 at the roots | `measured` the same way |
| Neck | 6.7 mm wide, 4.9 long | `measured` the same way |
| Shank thickness | 3.6 mm | `measured` the same way, seen at an angle |
| Coin slot | 1.6 mm wide, 1.2 deep | width `measured`, depth `estimated` |
| Long pockets in the shank | 1.4 mm deep | `estimated` |

The model's outline lies within about 5 to 7 percent of the knob's area in two photos of two different knobs.

Still to measure:

- [ ] The clip in the car that the teeth grip: width and thickness of its opening

## Installation

1. Fits last, through the panel into its holder.

Order from: worked out from the parts diagram, not from a BMW procedure. Confirm at the car.

## Printing

1. **Print plate 1 first.** It is one knob. Try it in a flap.
2. If it holds and comes out again, print plate 2 with five more.

| Plate | Time | Plastic |
|---|---|---|
| 1, one knob | 18 min | 1.5 g |
| 2, five knobs | 58 min | 7 g |

- **Settings in the print file:** black ASA, 0.16 mm layers, 4 walls, 40% gyroid, outer wall at 60 mm/s, tree supports on, 4 mm outer brim. Preheat the closed printer with the bed at 100 °C for an hour or more.
- **Direction:** lying down, so the shank and its teeth run along the layers. Standing up, the shank would snap off at the head.
- The STL files are turned for printing, with 0.4 mm taken off the lowest edge so that the part has something to stand on. The STEP files are whole.
- `check_print.py` reports floating or overhanging spots, because the shank lies above the bed. The print file has supports for them. In the sliced file, every spot that starts over air sits on a support or spans only a few millimeters. The underside of the shank will be a little rough.
- **Strength:** not tested.

## Models

| Version | Model | CAD | Print file |
|---|---|---|---|
| 0.1.0 | [cargo-flap-knob.py](source/cargo-flap-knob.py) (CadQuery, every size at the top) | [STEP](cad/cargo-flap-knob-51468401895.step), [STL](cad/cargo-flap-knob-51468401895.stl) | [3MF](print/cargo-flap-knobs-51468401895-0.1.0-asa.3mf) |

### Already published elsewhere

| Model | Site | Cost | Match | License |
|---|---|---|---|---|
| [BMW Z3 Coupe / M Coupe Trunk Push Pin](https://www.thingiverse.com/thing:6591386) | Thingiverse | Free | Likely | Not checked |

- **BMW Z3 Coupe / M Coupe Trunk Push Pin:** Made for this body style. Its title has no BMW number, so compare it with an original button.

None of these has been downloaded, measured or test fitted for this project. Check the license before using or changing one.
