# Center console, draft 13.11

The center console, drawn from one taken out of the car. `parts.csv` lists 264 parts: the console with its gauges, switches, plugs, 62 wires, screws, handbrake and shifter, and the neighbors that were fitted to it. **The STL and STEP files are in [interior/cad](../cad/)**, with the same names.

**For show only, never print or use a copy:** the pedals, handbrake, shifter, steering and lock parts.

**Status:** **not printed and not tested for strength.** Most outlines are measured to 1 to 2 mm in photos of a console taken out of the car. Do not print a part to fit a car without checking its row in `parts.csv` first.

The owner's photos and scans of 31 December 2026 were matched with cameras, then every outline was drawn with true lines and arcs and laid back over the photos. At the end the whole model was laid over all nine photos and corrected.

## What changed in 13.11

- **Steering wheel redrawn** and laid over three photos: leather rim with both side arms and the lower spoke, airbag cover, inserts, stitching, hub, and the cover behind the wheel, which is new. Outlines within 1 to 2 mm from the front, 2 to 4 mm from the side. For show only: never print or use it.
- The steering column leans 20.3 degrees, before it was 23, and points 3 degrees outward toward the rear. Tube, covers, stalks, lock and switches are set on that line. Open: at the firewall it passes 19 mm beside the hole in the car model.
- The headliner side edge is one smooth sweep. Over the rear side window its lower edge was 7 to 30 mm too high. Coat hook, grab handle and caps are redrawn from two photos through the open doors, which agree within 6 mm.

## What changed in 13.10

- The panel with the open box behind the seats is redrawn from true planes and arcs, fitted to 19,000 points of the owner's scan: half lie within 0.4 mm, nine in ten within 1.2 mm. The webs of its screw tongues are a guess.
- The tunnel carpet runs on to the slanted wall behind the seats, and the floor carpets meet it. Inner sill trim and its carpet sit 3 mm lower.
- **Passenger seat:** mirror the driver's seat and slide it 12 mm forward. Floor rails, bolts and belt parts stay.

## What changed in 13.9

- The parked seat belt is one smooth band that follows three photos within 7 mm. For show only: never print or use a copy.
- Map pocket fitted to the door steel of [door insides](../../door-inside/) 2.3, 16 to 22 mm deep. **Its depth stays a guess until it is measured;** the scan reads 24 to 30.
- Windshield pillar trim with a straight lower end, seat rear panel as one clean solid, seat wiring as plain tubes.

## What changed in 13.8

- The seat's backrest runs down behind the cushion and closes there with a rounded edge; before it ended in a ragged cut. That lower end is hidden in every photo, so it is estimated. Its lowest seam, the rear panel's edge and the release cable follow.
- Smaller STEP files of the door parts, now also one of the lower door panel.

## What changed in 13.7

- The front third of the lower door panel is redrawn from the owner's scan of the open door: 73 percent of 404 places lie within 3 mm of it, before it was 40. Load its eleven parts together.
- **The map pocket's depth is a guess until it is measured.** The scan reads 24 to 30 mm, but a raised bead in the door steel leaves room for only 17 to 20.
- Coin box, lid and spring sit 9.6 mm further out and no longer cut into the armrest's lip. How the box is fastened is not known.

## What changed in 13.6

- The storage net beside the passenger's legs hangs in one bent wire, now with its lower part. Corners read in photos of two cars, within 1 to 13 mm. What holds the uprights, and the peg behind the rear one, are not visible and guessed.

## What changed in 13.5

- Both raised places in the carpet beside the tunnel are 25 to 35 mm lower, as two photos through the open doors show. Floor mats, tape, heel pad and locks were laid on them again. They belong with the [underbody](../../underbody/) floor of the same day.
- Upper door panel and sill tread have smooth faces; the loudspeaker cover has its two cut corners.

## What changed in 13.4

- The scan of 29 December lies 24 mm too far forward behind the doors' front edge, so what was placed from it has moved: sill strip, its tread, foam and clips, and the seat floor rails. The strip is 793 mm long, before it was 731.
- Floor mats redrawn from two photos through the open doors. Each has a second turn lock beside the tunnel: seen on another 1999 M Coupe, not confirmed on this one.
- Footwell side trims meet the sill trim. Smooth clip plate behind the door panel.
- Open: the sill tread cuts into the lower side trim at its rear end. Clutch and gas pedal may sit 5 to 9 mm too far forward.

## What changed in 13.3

- Steering wheel spokes and the door pull handle have smooth faces instead of thousands of flat facets. The handle's foot no longer cuts into the armrest.
- Smooth opening around the hood release lever, room for the mirror switch in the handle's foam.
- Finer STL for the wheel rim, door panels and passenger kick panel, same shape. 14 parts in all. The airbag cover is for show only: never print or use it.

## What changed in 13.2

- Gas pedal with its hinge, stop and lever, both floor mats and the footwell net were traced again. The cameras used for 13.1 were wrong: the front ends of the mats were 2 to 4 cm off. Now about 10 mm, the pedal's foot 10 to 15 mm.
- One clean opening for the steering column in the knee panel; seat side covers smooth instead of faceted.

## What changed in 13.1

- The shell, brackets, knee bolsters, trim and gauges were measured again from three bench photos. 134 parts changed.
- The three stalks are redrawn from five photos: within 1 to 2 mm in every picture, their length along the car to about 5 mm.
- Ignition lock: what shows is placed to about 3 mm, everything behind it is an estimate. The smaller marks on the stalks are assumed.
- The driver's bracket is a mirror of the other one; no photo shows it.

## Files

- `parts.csv`: each part with its BMW number where known, material, what was measured and what was estimated
- `wiring.csv`: 62 wires with plug, pin, color, size and purpose. The facts come from BMW's 1999 wiring manual; check them against the car before any repair
- `step/obd_cover_upright.step`: the diagnostic socket's cover with sloped back ribs, for printing it standing up
- `source/`: build123d scripts, kept as a record. They need photos and scan data that are not here

Found while drawing: the storage box, both cup holders and the coin dish are one molded piece. The hazard switch has no frame of its own; the console's molded collar holds it. Rubber rings, not springs, hold both lids on their hinge rods. The console lid here only fills its place: print the lid from [its own folder](../../console-lid/).

Axes are the [car model](../../m-coupe-master/)'s: millimeters, X to the driver's side, Y to the rear, Z up, zero on the ground at the centerline under the front axle.

Found while drawing: the storage box, both cup holders and the coin dish are one molded piece. The hazard switch has no frame of its own; the console's molded collar holds it. Rubber rings, not springs, hold both lids on their hinge rods. The whole model was laid over all nine photos and corrected.

The gauge maker's and the console maker's lettering are left out.
