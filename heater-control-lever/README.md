# Heater control lever

The cream arm behind the heater control knobs. A pin on the arm rides in a track on the back of the knob, and the arm's far end pulls the cable.

**Status:** draft 1, not printed. Every size is estimated from one photo of a repaired lever. Do not fit it before checking the sizes below.

## BMW part numbers

None found for the lever alone. One owner was told that it [came only with the whole control box](https://zroadster.org/threads/heater-cable.20910/). BMW's 64518398743, "set of small parts f heater adjust.lever", has not been checked. It may be something else.

## Dimensions

| Size | Value | From |
|---|---|---|
| Pivot center to pin center | 37.2 mm | estimated |
| Pin center to cable hole center | 41.1 mm | estimated |
| Pivot center to cable hole center | 69.9 mm | estimated |
| Pivot bore | 9.2 mm | estimated |
| Hub | 14.1 mm wide, 13.4 mm on its lower 8 mm, 17 mm tall | estimated |
| Cable hole | 5 mm, with a 1.6 mm slot to the tip | estimated |
| Pin head | 3.8 mm, an M2 cap screw's head | an owner reports that it [fits without grinding](https://zroadster.org/threads/heater-cable.20910/), and that an M2.5 does not |
| Pin top above the arm | 8.9 mm, adjustable | estimated |

The scale assumes that the ball in the photo is about 3.8 mm across, so all the estimates can be 5 to 10 percent off together.

To measure:

- [ ] The three center distances above
- [ ] Pivot bore, and the post and clip that it turns on. The photo does not show whether the bore goes right through.
- [ ] Cable hole and slot, with the cable end
- [ ] Pin height, and the width and depth of the knob's track
- [ ] Space beside and below the arm at the bend, where this version is thicker than the original

Label every size `measured`, `scanned`, `catalog` or `estimated`.

## Different from the original

- The pin is steel, because the original's plastic pin snaps off. It is an M2 x 16 cap screw held by two M2 nuts, and its height can be set.
- The short arm is 9 mm wide instead of about 7.4, and the bend has a thicker root. Printed at the original's width, it fell short in the strength estimate.

## Installation

1. Press one M2 nut into the hex pocket under the bend.
2. Run the second nut up the M2 x 16 cap screw, then drive the screw down through the bend into the first nut.
3. Set the head's height to suit the knob's track, then tighten the upper nut against the arm.
4. Clip the lever onto its post, set the pin in the track, and push the cable end into its hole.

Order from: [an owner's thread](https://zroadster.org/threads/anyone-on-here-done-the-broken-heater-control-fix.65097/) for how the levers clip in, the rest worked out. Confirm at the car.

## Printing

- **Suitability:** good candidate
- **Material:** ASA. PETG for test fits only, no PLA.
- **Settings:** hub foot on the bed, 5 walls, 100% infill, 5 mm brim, tree supports. The long arm needs the supports, because its underside sits 6.8 mm above the bed.

## Strength

Estimated pass at a safety factor of 2, for a 20 N cable pull held for 1000 hours in a warm dash. The 20 N is a guess. Knob wear, screws and sudden loads are not covered.

## Models

| Version | Model | CAD | Print file |
|---|---|---|---|
| Steel pin, draft 1, on the `dev/climate-lever` branch | [source](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/climate-lever/heater-control-lever/source) | [STEP](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/climate-lever.step), [STL](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/climate-lever.stl) | [3MF](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/print/climate-lever.3mf) |
