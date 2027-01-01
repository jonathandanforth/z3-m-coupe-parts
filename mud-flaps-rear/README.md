# Mud flaps, rear

BMW accessory mud flaps for the rear wheels, sold as a pair. Not in the parts diagrams for this car.

**Status:** two drafts, shaped to phone scans of the left rear arch, about 5 mm either way. The right side is a mirror. **Not measured,** not printed, not fitted.

![Curved version, draft 3](images/curved.png)

## BMW part numbers

| Number | Version |
|---|---|
| 82169405192 | rear pair, no longer available from BMW |

- **Used per car:** 1 pair
- **Number from:** [retailer listing for the 1996 to 1998 Z3 roadster, not in the parts diagrams](https://www.bmwpartsdeal.com/parts/bmw-set_mud_flaps_rear-82169405192.html)

## Dimensions

No published sizes were found. To measure:

- [ ] Overall length, width and depth
- [ ] Wall thickness, and the shape of the edge lip
- [ ] Each clip socket: position, width, depth and slot
- [ ] Each screw hole: position and diameter
- [ ] Surface curve: a 3D scan with a ruler in frame
- [ ] Gap or overlap at each neighboring part
- [ ] How the original fixes to the car: screws, clips or both, and where
- [ ] Clearance to the tire at full suspension travel
- [ ] Shape of the wheel arch and bumper where it sits, from this car

Label every size `measured`, `scanned`, `catalog` or `estimated`.

## Installation

1. Clean the surface behind the flap.
2. Hold the flap in place and check that it clears the tire, also with the car loaded.
3. Fix it to the car. How the original attaches was not found.

Order from: worked out, not from a BMW procedure.

## Printing

- **Suitability:** good candidate (judgment, before measuring)
- **Material:** TPU, about 95A. PETG for test fits only, no PLA.
- **Printer:** 256 mm bed. Split the part if it is longer.

## Watch for

**Fit is not confirmed, and is less certain than the front.** The listing covers only the 1996 to 1998 Z3 roadster, and the M Coupe has wider rear arches. One [M Coupe owner](https://zroadster.org/threads/extremely-rare-z3-rear-mudflaps-brand-new-never-been-fitted.58223/) says they had this pair fitted. Shape the print to this car, not only to the original.

Dirt, salt and water collect behind mud flaps. Take them off regularly and clean behind them.

The flap sits close to a spinning tire. Check that it is tight and clears the tire before driving.

This is not the [rear wheel housing splash guard](../rear-mudguard-strip/), which is a separate part.

## Drafts

The curved version was redrawn on 28 December 2026 from photos of a [genuine set](https://www.ebay.com/itm/960287019118) (82169405192). No copies of the photos are kept here. If you downloaded draft 2, do not print it.

- **Material:** TPU 68D (Bambu "TPU for AMS"), which replaces the 95A suggested above. 95A bent too far in the estimate.
- **Curved:** two glued pieces a side, because a whole flap is about 400 mm tall. The arm laps the lower piece by 19 mm. 5 walls, solid, with supports, about 640 g a side. The BMW logo and leather grain are not modeled, and the ribs and five screws are not BMW's.
- **Curved, gaps in the model:** 55 mm to the tire at the bottom, 19 mm at the top of the arm. The car model's body overlaps the flap by up to 3.5 mm in places, because it is a few mm bigger than the scans.
- **Curved, strength:** a 20 N push on the bottom edge moves it 15 mm in a computer estimate, with a safety factor of about 3. The glue, the screws' grip and repeated loads are not tested.
- **Flat:** print its trial template in any cheap filament first and hold it up. Solid, no supports, about 305 g each. Model clearance is 25 mm to the tire and 4 mm to the bumper.
- **Hardware, flat version:** eight No. 10 x 1.25 in stainless pan-head self-tapping screws with 3/4 in washers, into plastic only. What is behind that plastic is not known.
- Clearance was not checked at full suspension travel. Have someone qualified check the design before it is used on the road.

The source leaves out the scanned arch surface, so the parts open but the full assembly does not. The curved shapes are imported from the STL files in `cad/`. The scripts are kept as a record. They need the private scans and photos, and their paths need editing, before they run elsewhere.

## Models

| Version | Model | CAD | Print file |
|---|---|---|---|
| Curved, like BMW's, draft 3 | [source](source/curved/) | [STL](cad/), two pieces a side | not here yet |
| Flat ribbed panel, draft 1 | [source](source/flat/) | [STEP](cad/flat-flap-left.step), [STL](cad/) | [left](print/flat-flap-plate-1-tpu.3mf), [right](print/flat-flap-plate-2-tpu.3mf), [trial template](print/flat-trial-template.stl) |
