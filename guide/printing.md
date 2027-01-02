# Printing: what we learned

From real prints on a Bambu Lab P1S (0.4 mm nozzle, textured plate) in December 2026. **Printed** means seen on a real print. **Computer** means calculated only.

## Material

ASA for anything in the car. PETG is fine for test fits. PLA softens near 60 °C, so use it only for a quick fit check.

## ASA

- **Printed:** heat the closed printer with the bed at 100 °C for 1 to 2 hours first, for small parts too. From a cool start the corners lifted badly. The chamber read 39 °C after an hour.
- **Printed:** two round brim tabs on a hidden bottom edge held a 226 mm lid flat. Keep brims off edges people see.
- **Printed:** 0.16 mm layers with outer walls at 60 mm/s look good. 0.12 mm added over two hours.
- **Computer, fits the photos:** a long rib lying level in the print cools as one bar and pulls the ends of a long part sideways. That is the likely cause of a line about 40 mm up on every full console lid. Avoid long level ribs. No print has proven a cure yet.

## Overhangs and supports

- Keep overhangs within 45° of vertical, bridges under about 12 mm, walls at least 0.8 mm, and 1.2 mm or more where they carry load. Nothing may start in mid-air.
- **Printed:** tree supports set to manual, painted only under what truly hangs, used 4 g. Automatic supports used 17 to 32 g on the same lid.
- A face that rests on supports comes out rough. Turn working faces such as latch teeth away from them.
- Thin points in raised or cut symbols print ragged. Use strokes of even width.

## Surface

- **Favorite to touch:** satin. Ironed top faces at 10% flow, 0.15 mm spacing and 30 mm/s, on 0.16 mm layers. Ironing works only on level faces that point up.
- Fuzzy skin works only on walls that stand upright.
- On gently curved tops, stipple, leather, pebble, flow and web hide the layer steps. Smooth, hammered and probably dimple don't.
- Tight leather failed on a level face printed face up.
- A textured face lying on the plate can start as over a thousand loose dots. Join them into one sheet.
- Texture goes on last. It cuts up to 0.5 mm into the wall, so add that back on the inside, and keep it off mating faces, snaps and moving parts.
- Tell the person before the print if the finish will look different.

## Print files

Make a 3MF only when asked.

- Put the BMW number in the file name, after the part and before the version: `door-coverings-51418407767-51418407768-0.1.0-asa.3mf`.
- Give it a new version number, and replace the old name everywhere inside (title, object, plate). The printer's screen shows it.
- **Open it in Bambu Studio before printing** and check the support grams, brim tabs on the first layer, layer height, walls and infill. Painted supports and brim tabs can vanish from a hand-written 3MF without any warning.
- Hand-written brim tabs need the mesh centered in z, half the height in the plate item's transform, and the tab at z = -height/2 - 0.02.
- Check the mesh **inside** the 3MF, not only the STL it came from.
- Quote times from Bambu Studio only. PrusaSlicer's grams are close but its hours are not.

## After the print

Ask for a close-up in good light. A dark photo can't show that a part is clean. Then record the version, material, settings, result and fit in the part's README and changelog, and update the main README.

The full history behind these lessons is in [printing-lessons/LESSONS.md](https://github.com/jonathandanforth/z3-m-coupe-parts/blob/dev/drafts/printing-lessons/LESSONS.md) on the drafts branch. The [texture library](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/drafts/texture-library) there has a script that puts a texture on any curved part.
