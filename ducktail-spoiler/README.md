# Ducktail spoiler, three-piece

BMW accessory spoiler for the Z3 coupe and M Coupe. A center piece sits on the tailgate, and a left and right piece carry the line around onto the fenders.

**Status:** draft, fitted to a phone scan of the car. The scan's scale has not been checked with a tape measure, so it can be about 1.5 percent off. Not printed or test fitted.

## BMW part numbers

| Number | Version |
|---|---|
| 82110004278 | three-piece kit, no longer available from BMW |

- **Used per car:** 1 kit
- **Number from:** [BMW accessory listing at ECS Tuning, not in the parts diagrams](https://www.ecstuning.com/b-genuine-bmw-parts/rear-spoiler-z3cpe-no-longer-available/82110004278/)

## Dimensions

| Size | Value | From |
|---|---|---|
| Center piece width | 988 mm | scanned, scale unchecked, about 1.5 percent either way |
| Lip height at the tailgate gap | 76 mm | estimated from photos, about 5 mm either way |

Still to measure:

- [ ] Overall length, width and depth
- [ ] Wall thickness, and the shape of the edge lip
- [ ] Each clip socket: position, width, depth and slot
- [ ] Each screw hole: position and diameter
- [ ] Surface curve: a 3D scan with a ruler in frame
- [ ] Gap or overlap at each neighboring part
- [ ] Scan scale, checked against a tape measure on the car
- [ ] Gap at the tailgate edge on each side
- [ ] Rear wiper pivot and parked arm

Label every size `measured`, `scanned`, `catalog` or `estimated`.

## Installation

1. Test fit all three pieces together with the tailgate shut, and check the gaps with it opening and closing.
2. Sand, prime and paint before mounting.
3. Bond the center piece to the tailgate first, then line up the left and right pieces to it. The gaps between them must stay open so the tailgate can move.

Order from: the current model, which leaves 1 mm for adhesive. How BMW's kit was attached is not confirmed.

## Printing

- **Suitability:** possible, likely needs splitting or surface work (judgment, before measuring)
- **Material:** ASA. PETG for test fits only, no PLA.
- **Printer:** 256 mm bed. Split the part if it is longer.

## Watch for

Wide exterior part held on by adhesive. If a piece comes off at speed it is dangerous to others, so test the bond hard before driving. This is a different part from the [rear spoiler](../rear-spoiler/), 51718401850, which is the one in the BMW diagram. Whether both can be on the car at once is not confirmed.

## Draft

![Plain version, first draft](images/plain-draft-1.png)
![Wiper cutout version](images/wiper-cutout.png)

The pictures show the shapes before they were fitted to the scan. The files were refitted on 28 December 2026 to the redrawn tailgate, and sit about 1 mm off it. **Do not use older files:** their middle piece touches the tailgate or leaves a gap by the wiper. The side pieces can still be up to 1 mm off the rear fenders of the car model, which were smoothed afterwards. Each STL holds all the printed sections in place: five for the center and two for each side.

- **Plain:** about 80 mm tall in the middle. It runs into the rear wiper hub by up to about 9 mm, so the wiper has to come off.
- **Wiper cutout:** the same shape from behind, with a scoop on the glass side. It clears the parked wiper by about 5 mm. The wiper's sweep has not been checked.

Before printing, measure the tailgate from gap to gap just above the badge. The scan says 996 mm.

An [airflow simulation](airflow/results.md) at 70 mph found no dependable change in drag or lift from either version. It used slightly earlier shapes.

## Models

| Version | Model | CAD | Print file |
|---|---|---|---|
| OEM copy, plain | not here yet | [STL](cad/ducktail-plain.stl) | not here yet |
| Alternative, with rear wiper cutout | not here yet | [STL](cad/ducktail-wiper-cutout.stl) | not here yet |
