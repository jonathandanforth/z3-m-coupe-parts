# Heater control levers

Three arms behind the heater control knobs. A pin on each arm rides in a groove on the back of a knob's dial, and the arm's far end pulls a cable.

![The three levers, four views](https://raw.githubusercontent.com/jonathandanforth/z3-m-coupe-parts/dev/climate-lever/heater-control-lever/images/four-views.png)

**Status:** the pale lever with a steel pin, 0.2.2, is ready for a first test fit. The other two are draft 2.2. Nothing has been printed or tried in a car. The pale lever's sizes come from five photos and a scan that agree with each other. On the red and green levers the heights, the cable ends and the clip are estimates, and **the green lever's pin is a guess.**

| Lever | Works | Sits | How sure |
|---|---|---|---|
| Pale | heat, from the temperature dial | middle | small sizes within about 0.3 mm, overall length within about 1 percent |
| Red | windshield air, from the air direction dial | on top, its shaft carries the other two | outline within about 1 mm |
| Green | floor and face vents, from the air direction dial | underneath | mostly hidden in every photo, about 3 mm |

## BMW part numbers

None found for the levers alone. One owner was told that they [came only with the whole control box](https://zroadster.org/threads/heater-cable.20910/). BMW's 64518398743 (64 51 8 398 743), "set of small parts f heater adjust.lever", has not been checked. It may be something else.

## Dimensions

| Size | Pale | Red | Green | From |
|---|---|---|---|---|
| Pivot center to pin center | 37.3 mm | 37.1 mm | 33 mm | pale: photos and scan. Red: scanned. Green: estimated |
| Pivot center to cable hole center | 65.4 mm | 65.8 mm | 65.8 mm | pale: photos. Red: scanned. Green: estimated |
| Arm width | 11.5 to 12.2 mm | 13, 13.5 mm | 11 mm | pale: photos. Red: scanned. Green: estimated |
| Arm thickness | 6.4 mm, 5.7 mm on the long arm | 4.8 mm | 6 mm | pale: photos. Others estimated |
| Step between the two arms | 2.9 mm on the front, 3.6 mm on the back | none | none | photos |
| Hub | 13 mm wide, 16.8 mm tall | 13.3 mm wide | 16 mm wide, 8.9 mm tall | pale: photos. Others estimated |
| Pivot bore or shaft | 9 mm bore | 8.6 mm shaft | 9 mm bore | pale: photos. Others estimated |
| Pin | ball 4.5 mm, stem 3.6 mm, 6.5 mm tall | same | guess | [an owner's calipers](https://zroadster.org/threads/heater-cable.20910/) |
| Cable hole | 5.9 mm, with a 2.1 mm slit | same | same | pale: photos. Others estimated |

How the pale lever was measured: the camera position was worked out for five photos at once, four of a loose lever and one of the owner's panel. One of them shows the lever on a sheet of letter paper, which sets the scale. The features match in all five within about 3 pixels. A switch with known hole spacing on the scanned panel gives a second scale, which differs by about 1 percent. The four photos belong to other people and are linked, not copied: [pins and side views](https://zroadster.org/threads/heater-cable.20910/), [front](https://zroadster.org/threads/anyone-on-here-done-the-broken-heater-control-fix.65097/).

Two caliper readings would settle the rest: **the bore** and **the cable hole** of the pale lever.

Also unknown:

- [ ] Knob grooves: width and depth
- [ ] Red lever: shaft diameter, length, and the clip at its end
- [ ] Green lever: where its pin is, and its shape under the dial

## Checks

![The model's lines over a photo of the panel's back](https://raw.githubusercontent.com/jonathandanforth/z3-m-coupe-parts/dev/climate-lever/heater-control-lever/images/model-lines-on-photo.jpg)

- Laid over the photo and the scan, the red and pale levers' edges and ribs follow the originals within about 1 mm. The pale lever also follows its edges in the three close photos of a loose one.
- The thinnest wall is 0.97 mm, beside the cable slot.
- In ten positions across the range, no lever hits another lever or a dial. The dials are rough tracings, so this is a check of the layout, not of the fit.
- In a motion simulation, turning each dial moved its lever through its pin: pale 23 degrees, red 25 degrees.
- No strength test yet.

## Steel pin version, 0.2.2

![The heat lever, four views](images/heat-lever.png)

The pale lever with an M2 x 10 cap screw (ISO 4762) in place of the molded pin, **which is the part that snaps**, and two M2 nuts (ISO 4032). The screw's head stands 6.5 mm out from the arm, like the original pin. One owner reports that an M2 head [fits the groove without grinding](https://zroadster.org/threads/heater-cable.20910/), and that an M2.5 does not. The corner of the bend stands 1.8 mm further out than the original, so that the nut has a wall around it. In the model it clears the dial and the other levers in the same ten positions.

## Printing

- **Suitability:** the pale lever is a good candidate once measured. The red one's shaft and clip are thin.
- **Material:** ASA. PETG for test fits only, no PLA.

The 0.2.1 print file was removed, because its cable hole and short arm were too small. The print file for 0.2.2 holds the pale lever with the steel pin: 51 min, 7 g. It is a **test fit**.

- **Settings in the print file:** black ASA, 0.16 mm layers, 4 walls, 40% gyroid, outer wall at 60 mm/s, tree supports on, 5 mm outer brim. Preheat the closed printer with the bed at 100 °C for an hour or more.
- **Direction:** lying flat, with the pivot upright, the same way as in the STL file. Because the pin is a steel screw, it doesn't matter that the layers lie flat under it.
- `check_print.py` reports floating or overhanging spots, because every side of this lever has something that hangs over. The print file has supports for them. In the sliced file, every spot that starts over air sits on a support.
- **Strength:** not tested.
- The red and green levers have no print file. The red one's shaft and clip are thin, and the green one's pin is a guess.

Have someone qualified check the design before you use it.

## Models

The steel pin lever is here. The other files stay on the `dev/climate-lever` branch until the sizes are measured.

| Version | Model | CAD | Print file |
|---|---|---|---|
| 0.2.2, heat lever with steel pin | [source](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/source/heat_lever_steel_pin.part.txt) | [STEP](cad/heat-lever.step), [STL](cad/heat-lever.stl) | [3MF](print/heater-control-lever-0.2.2-test-fit-asa.3mf) |
| Draft 2.2, all three as the original | [source](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/climate-lever/heater-control-lever/source) | Pale: [STEP](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/pale-lever-draft2.2.step), [STL](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/pale-lever-draft2.2.stl). Red: [STEP](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/red-lever-draft2.2.step), [STL](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/red-lever-draft2.2.stl). Green: [STEP](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/green-lever-draft2.2.step), [STL](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/green-lever-draft2.2.stl). [All with the dials](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/climate-lever/heater-control-lever/cad/heater-levers-assembly-draft2.2.step) | none |
