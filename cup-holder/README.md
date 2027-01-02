# Cup holder

Drink holder in the center console, with a hinged lid.

**Status:** the lid is ready for a first test fit (0.13.1, not printed yet). The cup holder under it is drawn, but the depth of its cups is a guess, so it has no print file.

![Inside and outside of the lid](images/cup-holder-lid.png)

## BMW part numbers

| Number | With spaces | Version |
|---|---|---|
| 51168398250 | 51 16 8 398 250 | until 9/1999 |
| 51168413622 | 51 16 8 413 622 | from 9/1999, with coin box |
| 51168413638 | 51 16 8 413 638 | from 9/1999, insert |

- **Used per car:** 1
- **Number from:** [1999 M Coupe parts diagram](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/vehicle_trim/storing_partition.html)

## Dimensions

| Size of the lid | Value | From |
|---|---|---|
| Length x width | 166 x 83.6 mm | `measured` from five photos and two caliper sizes, 1 to 1.5 mm |
| Height | 26 mm in front, 29 mm at the hinge | `measured` the same way |
| Hinge line, place of the latch, grip lines | | `measured` the same way |
| Slot for the hinge rod | 3.5 mm | `estimated`, for a rod of 3.0 to 3.3 mm |
| Hinge plates and pegs for the rubber rings | | `estimated` |
| Latch hook | | `estimated` |
| Wall | 2.2 mm | `estimated` |

The lid was drawn from a 1999 M Coupe with a coin dish molded into the same piece. Which of the three numbers above that is has not been checked, so compare yours with the picture. The file names carry the two numbers for a whole drink holder, because it could be either.

The storage box, both cup holders and the coin dish are one molded piece, about 180 x 399 x 112 mm. It is longer than a 256 mm bed.

Still to measure:

- [ ] Length of the lid, with a ruler, and diameter of its hinge rod
- [ ] Depth of the cups and thickness of their walls

## Different from the original

The lid has a shallow hollow inside one front corner, 0.3 mm clear of the small upright tab on the cup holder. Without it the drawing touched the tab. The original may have more room there.

## Installation

1. The cup holder fits after the console is in and before the tray frame.
2. The lid sits on its own hinge rod. Two rubber rings, not springs, pull it open. Reuse the car's rod and rings.

Order from: worked out from the parts diagram and photos, not from a BMW procedure. Confirm at the car.

## Printing

One plate: 5 h 41 min, 75 g with supports.

1. **Measure your old lid and its hinge rod first.** The lid should be 166 mm long. Earlier readings from one photo and one phone scan gave 160 and 174 mm, so check this before a print of almost six hours. The slot takes a rod of 3.0 to 3.3 mm. The storage box lid next to it has a 3.11 mm rod.
2. Print the lid. Try it on the rod without the rubber rings, then close it gently to see if the latch meets its slot.

- **Settings in the print file:** black ASA, 0.16 mm layers, 4 walls, 40% gyroid, outer wall at 60 mm/s, tree supports on, 8 mm outer brim. Preheat the closed printer with the bed at 100 °C for an hour or more.
- **Direction:** standing on the long side without the latch. The layers then run along the latch and the hinge plates, and don't pull apart when they bend.
- `check_print.py` reports floating or overhanging spots, because the upper long side, the latch and one hinge plate hang over. The print file has supports for them. In the sliced file, every spot that starts over air sits on a support or spans only a few millimeters.
- The STL file is turned for printing. The STEP file sits where the lid sits in the car.
- **Strength:** not tested.

## Watch for

Two versions by build date. Check the date on the door jamb.

## Models

| Version | Model | CAD | Print file |
|---|---|---|---|
| Lid 0.13.1 | drawn for the [interior model](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/drafts/interior), then [relieved](source/relief.py) | [STEP](cad/cup-holder-lid-51168398250-51168413622.step), [STL](cad/cup-holder-lid-51168398250-51168413622.stl) | [3MF](print/cup-holder-lid-51168398250-51168413622-0.13.1-test-fit-asa.3mf) |
| Cup holder | drawn, cup depth is a guess | none yet | none yet |

### Already published elsewhere

| Model | Site | Cost | Match | License |
|---|---|---|---|---|
| [BMW Z3 center console with two cup holders](https://makerworld.com/en/models/1129209-bmw-z3-cub-holder-center-console) | MakerWorld | Free | Alternative | CC BY-NC-SA 4.0 |
| [BMW E36 Z3 Cup Holder](https://makerworld.com/en/models/2388879-bmw-e36-z3-cup-holder) | MakerWorld | Free | Alternative | No sharing of files or prints, or of changed versions |
| [BMW Z3 cup holder](https://www.thingiverse.com/thing:4948918) | Thingiverse | Free | Alternative | Not checked |

- **BMW Z3 center console with two cup holders:** Replaces more than the cup holder. Also on [Printables](https://www.printables.com/model/748910-bmw-z3-center-console).
- **BMW E36 Z3 Cup Holder:** Listed for the 1997 to 2002 Z3. No reviews yet.

None of these has been downloaded, measured or test fitted for this project. Check the license before using or changing one.
