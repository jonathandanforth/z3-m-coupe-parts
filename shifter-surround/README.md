# Shifter surround

Lower console trim around the shifter, listed by BMW as "cover storage compartment, bottom".

**Status:** the trim itself is not released. A repair for it is: window switch brace 0.9.4, **for a dry fit only, don't glue it in yet.** The brace is not printed yet.

## Window switch brace

The window switches push through this trim when its thin edges crack. The brace goes under the original trim from below, with the console out of the car, and holds the switch from behind.

![Passenger brace 0.9.4, four views](images/window-switch-brace-0.9.4-passenger.png)

- **Why dry fit only:** the room around it was measured in photos, to 1 to 2 mm, and the gaps are only about 1 mm. Versions up to 0.9.3 would have hit the console frame. Strength and glue have not been tested on this shape.
- **What is proven:** the setting tool and a test piece of an earlier version were printed, and the switch clicked in well. The pocket for the switch is unchanged. The switch itself was `measured` with calipers.
- **Which one:** take `plain` if the trim's edge is whole, or the one with a new front or rear wall where yours has broken away. The print file holds the set for the owner's car: passenger with a new rear wall, driver plain, and the setting tool that fits both sides.

The dry fit should show:

1. The brace goes straight up until the setting tool's plate lies flat on the trim.
2. It touches neither the frame's ledge in front nor the frame's wall behind.
3. The tab's hole lines up with the ledge screw. Note the gap there, it sets how many washers go in.
4. With the steel bracket back on, its screw clears the brace and the switch.
5. The switch clicks in, and its plug passes through the floor.
6. The setting tool goes in by hand.

Print file: ASA, 0.2 mm layers, no supports, braces solid with 6 walls. One plate, 2 h 7 min, 56 g.

## BMW part numbers

| Number | Version |
|---|---|
| 51162491396 | black |
| 51168411423 | beige |
| 51162491397 | gray |
| 51162491398 | Kyalami |
| 51162491399 | Imola red |
| 51162491400 | Estoril blue |
| 51162491401 | evergreen |

- **Used per car:** 1
- **Number from:** [1999 M Coupe parts diagram](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/vehicle_trim/storing_partition_cover.html)

## Dimensions

No published sizes were found. To measure:

- [ ] Overall length, width and depth
- [ ] Wall thickness, and the shape of the edge lip
- [ ] Each clip socket: position, width, depth and slot
- [ ] Each screw hole: position and diameter
- [ ] Surface curve: a 3D scan with a ruler in frame
- [ ] Gap or overlap at each neighboring part

Label every size `measured`, `scanned`, `catalog` or `estimated`.

## Installation

1. Fit the [shifter covering insert](../shifter-insert/) and boot to it, then clip it to the console, then the shift knob.

Order from: BMW repair instruction 51 16 200, 25 11 000 ([M Coupe repair instructions](https://workshop-manuals.com/bmw/3_series_e36/m_coupe_s52_coupe/2_repair_instructions/51__body_equipment_(coupe)/)). Order of the small pieces is inferred. Confirm at the car.

**Fasteners:** 51167896796 (clip), 10 in this diagram.

## Printing

- **Suitability:** good candidate (judgment, before measuring)
- **Material:** ASA. PETG for test fits only, no PLA.
- **Printer:** 256 mm bed. Split the part if it is longer.

## Watch for

Also made in other interior colors as 51162491397 to 51162491401.

## Models

| Version | Model | CAD | Print file |
|---|---|---|---|
| OEM copy | [draft](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/drafts/shifter-trim), one piece with stronger switch mounts | on `dev/drafts` | none yet |
| Window switch brace 0.9.4, dry fit only | [source](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/drafts/window-switch-brace) on `dev/drafts` | [eight braces and the setting tool](cad/) | [3MF](print/window-switch-brace-0.9.4-dry-fit-asa.3mf) |

### Already published elsewhere

| Model | Site | Cost | Match | License |
|---|---|---|---|---|
| [BMW Z3 - M Style Centre Console Lower Trim Piece](https://www.crealitycloud.com/model-detail/bmw-z3m-style-centre-console-lower-trim-piece) | Creality Cloud | Free | Likely | Not checked |
| [BMW z3 m center console shift trim LHD](https://cults3d.com/en/3d-model/various/bmw-z3-m-center-console-shift-trim-lhd) | Cults | Paid | Likely | Not checked |

- **BMW Z3 - M Style Centre Console Lower Trim Piece:** Probably made to give a regular Z3 the M look, so check it against an M console.
- **BMW z3 m center console shift trim LHD:** Left-hand drive.

None of these has been downloaded, measured or test fitted for this project. Check the license before using or changing one.
