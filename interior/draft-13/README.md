# Center console, draft 13

The new center console, still being drawn. 152 parts so far: one-piece shell, shifter trim and ring, gauge panel, steel brackets, both knee bolsters, the three gauges, warning chime, lighter socket, dash switches, window switches, the diagnostic socket with its cover, the storage box with cup holders and coin dish, both lids with their hinge parts, the grille, the hazard switch, the rear box, the handbrake, the shift lever with its boots, the door coin box, the quarter trim, the tunnel carpet, the plugs with their 62 wires, and the screws and small parts. It will replace the console parts of [draft 12.1](../).

**For show only, never print or use a copy:** the handbrake and shifter parts.

**Status:** in progress, **not printed and not tested for strength.** Most outlines are measured to 1 to 2 mm in photos of a console taken out of the car. Do not print a part to fit a car without checking its row in `parts.csv` first.

The owner's photos and scans of 31 December 2026 were matched with cameras, then every outline was drawn with true lines and arcs and laid back over the photos.

## Files

- `step/`: one file per part. `obd_cover_upright` is the diagnostic cover with sloped back ribs, for printing it standing up. STL files come with the finished draft
- `stl/console_lid.stl`: a copy of the [printed replacement lid](../../console-lid/), to fill its place. Print the lid from its own folder, not from here
- `parts.csv`: each part with its BMW number where known, material, what was measured and what was estimated
- `wiring.csv`: 62 wires with plug, pin, color, size and purpose. The facts come from BMW's 1999 wiring manual; check them against the car before any repair
- `source/`: build123d scripts, kept as a record. They need photos and scan data that are not here

Axes are the [car model](../../m-coupe-master/)'s: millimeters, X to the driver's side, Y to the rear, Z up, zero on the ground at the centerline under the front axle.

Found while drawing: the storage box, both cup holders and the coin dish are one molded piece. The hazard switch has no frame of its own; the console's molded collar holds it. Rubber rings, not springs, hold both lids on their hinge rods. Still to come: corrections from laying the whole model over every photo.

The gauge maker's and the console maker's lettering are left out.
