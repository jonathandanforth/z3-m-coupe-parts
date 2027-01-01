# Heater control levers

Three arms behind the heater control knobs. A pin on each arm rides in a groove on the back of a knob's dial, and the arm's far end pulls a cable.

![The three levers, four views](https://raw.githubusercontent.com/jonathandanforth/z3-m-coupe-parts/dev/climate-lever/heater-control-lever/images/four-views.png)

**Status:** draft 2, not printed, not tried in a car. The outlines are read from a phone scan and a photo of one panel. Heights, the cable ends and the clip are estimates, and **the green lever's pin is a guess.** Draft 2.1 is the pale lever with a steel screw in place of its pin.

| Lever | Works | Sits | How sure |
|---|---|---|---|
| Pale | heat, from the temperature dial | middle | outline within about 1 mm |
| Red | windshield air, from the air direction dial | on top, its shaft carries the other two | outline within about 1 mm |
| Green | floor and face vents, from the air direction dial | underneath | mostly hidden in every photo, about 3 mm |

## BMW part numbers

None found for the levers alone. One owner was told that they [came only with the whole control box](https://zroadster.org/threads/heater-cable.20910/). BMW's 64518398743, "set of small parts f heater adjust.lever", has not been checked. It may be something else.

## Dimensions

| Size | Pale | Red | Green | From |
|---|---|---|---|---|
| Pivot center to pin center | 37.1 mm | 37.1 mm | 33 mm | scanned. Green estimated |
| Pivot center to cable hole center | 64.5 mm | 65.8 mm | 65.8 mm | scanned for red, others estimated |
| Short arm width, long arm width | 11.6, 13.5 mm | 13, 13.5 mm | 11 mm | scanned |
| Arm thickness | 5 mm, 6.2 mm on the long arm | 5.5 mm | 6 mm | estimated from side photos |
| Hub | 13.8 mm wide, 15.6 mm tall | 13.3 mm wide | 16 mm wide, 8.9 mm tall | estimated |
| Pivot bore or shaft | 9 mm bore | 8.6 mm shaft | 9 mm bore | estimated |
| Pin | ball 4.5 mm, stem 3.6 mm, 6.5 mm tall | same | guess | [an owner's calipers](https://zroadster.org/threads/heater-cable.20910/) |
| Cable hole | 4.8 mm, with a 1.5 mm slit | same | same | estimated |

The scale comes from a switch on the same panel whose hole spacing is known, so everything can be 2 to 3 percent off together.

To measure:

- [ ] Pale lever: bore, cable hole and slit with the cable end in it, thickness of both arms
- [ ] Knob grooves: width and depth
- [ ] Red lever: shaft diameter, length, and the clip at its end
- [ ] Green lever: where its pin is, and its shape under the dial

## Checks

![The model's lines over a photo of the panel's back](https://raw.githubusercontent.com/jonathandanforth/z3-m-coupe-parts/dev/climate-lever/heater-control-lever/images/model-lines-on-photo.jpg)

- Laid over the photo and the scan, the red and pale levers' edges and ribs follow the originals within about 1 mm.
- In ten positions across the range, no lever hits another lever or a dial. The dials are rough tracings, so this is a check of the layout, not of the fit.
- In a motion simulation, turning each dial moved its lever through its pin: pale 25 degrees, red 25 degrees.
- No strength test yet.

## What changed from draft 1

Draft 1 was one lever, sized from a photo of someone's repair. Its pin sat about 4 mm too far inside the bend, its short arm was too narrow and too deep to clear the dial, and it had no ribs on the back. It had a steel screw for a pin. Draft 2 copies the original molded pin, **which is the part that snaps.**

## Steel pin version, draft 2.1

The pale lever with an M2 x 10 cap screw (ISO 4762) as its pin and two M2 nuts (ISO 4032). One owner reports that an M2 head [fits the groove without grinding](https://zroadster.org/threads/heater-cable.20910/), and that an M2.5 does not. The corner of the bend stands 1.5 mm further out than the original, so that the nut has a wall around it. In the model it clears the dial and the other levers in the same ten positions.

1. Press one nut into the hex pocket on the back.
2. Run the other nut up to the screw's head, then drive the screw through from the dial side into the first nut.
3. Set the head 6.5 mm out from the arm, then tighten the outer nut against the arm.

## Installation

1. Put the green lever on the back of the base plate, then the pale lever on top of it, with its pin toward the dial.
2. Push the red lever's shaft down through both hubs and the plate until its clip catches.
3. Turn each dial until its groove meets the lever's pin.
4. Press each cable end into its hole, with the cable in the slit.

Order from: [an owner's thread](https://zroadster.org/threads/anyone-on-here-done-the-broken-heater-control-fix.65097/) for how the levers clip in, the rest worked out. Confirm at the car.

## Printing

- **Suitability:** the pale lever is a good candidate once measured. The red one's shaft and clip are thin.
- **Material:** ASA. PETG for test fits only, no PLA.
- **Settings:** not worked out for draft 2. Every side of the pale lever needs some support. Standing it on the outer edge of the short arm should make the pin stronger than printing it flat.

Have someone qualified check the design before you use it.

## Models

The files are on the `dev/climate-lever` branch until the sizes are measured.

| Version | Model | CAD |
|---|---|---|
| Draft 2.1, heat lever with steel pin | [source](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/source/heat_lever_steel_pin.part.txt) | [STEP](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/heat-lever-steel-pin-draft2.1.step), [STL](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/heat-lever-steel-pin-draft2.1.stl) |
| Draft 2, all three as the original | [source](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/climate-lever/heater-control-lever/source) | Pale: [STEP](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/pale-lever-draft2.step), [STL](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/pale-lever-draft2.stl). Red: [STEP](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/red-lever-draft2.step), [STL](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/red-lever-draft2.stl). Green: [STEP](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/green-lever-draft2.step), [STL](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/green-lever-draft2.stl). [All with the dials](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/heater-levers-assembly-draft2.step) |
