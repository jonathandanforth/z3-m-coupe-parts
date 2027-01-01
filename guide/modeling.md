# Modeling a part

## Tools

- Most parts here were made in Claude's **3D Builds**, whose editable source is Partdown (`.part.txt`, `.asm.txt`). Keep those files in `source/`.
- Bodywork and large sets were scripted in Python on OpenCascade (OCP). CadQuery, build123d, OpenSCAD, FreeCAD and Fusion are all fine too. What matters is that `source/` can be changed and rebuilt by someone else, and that `cad/` has a STEP and an STL. If your tool only makes meshes, say so in the README.
- Name every size that matters as a parameter, with a comment saying where it came from.

## Axes

Millimeters, full size. A part that touches the car uses the car model's axes, so that files drop into place together:

- zero on the ground, on the centerline, under the front axle
- **+X to the car's left** (driver's side in the US), **+Y to the rear**, **+Z up**
- the rear axle is at Y 2459

The car model is in `m-coupe-master/` on the `dev/drafts` branch. Its `part-list.csv` says for each part whether it is detailed or only a stand-in. A small part may use its own axes if its README describes them. Export print files separately, turned the way they print.

## Shape

- **Draw what a factory would make.** Smooth pressings, even walls, clean radii. If a bump has no purpose, it is probably scan noise.
- **High detail where it shows:** real edge radii, clips, ribs, molded recesses. No visible flat facets on curves.
- **Mark guesses.** Where nothing shows a hidden face, a simple stand-in is fine, if the README lists it as one.
- **Don't assume left and right mirror.** Check lettering, wheels, patterns and part numbers. The low beam pattern faces the same way on both sides.
- **One physical piece, one file.** Pieces that click together are separate parts, and a molded unit is one part.
- **Coupe and roadster share many parts but not all.** Door shells match, door glass doesn't. Compare BMW numbers.
- After each change, look from every side, including underneath, beside the reference photo. Moving or tilting one rib changes its other edges. That once bent a rib by 4.5 mm and nobody saw it until it was printed.
- After changing the inside of a shell, subtract the smooth outer body. Anything left over is sticking out.

## Fit

- Check against **every** neighbor, not just the part it attaches to. A setting tool was 26 mm wide where only 23 to 24 mm were free, and a brace hit the frame behind it.
- Look for what is already bolted there: brackets, screw heads, wires, ledges.
- Say early how much of the car has to come apart to fit the part.
- Try each fit in the model with the sizes 0.5 mm larger and smaller before a file goes out.
- Clearances that worked on a tuned printer in PLA, per side: press fit 0.03 mm, insert in a pocket 0.07, sliding 0.10, drop-in 0.20. ASA shrinks more, so print a test piece.

## Repairs and jigs

- **Never locate a repair from the feature that breaks.** Use something that is still there on every car.
- Design for all cars with that part, whether the original is whole or torn, not for one car's damage.
- Glued parts: put the glue on the new part at the bench, and let it grip posts and ribs in pockets. Work out the pull on the glue as well. A test that treats glued faces as rigid says nothing about the glue.
- Give a jig a key or an arrow so that it can't go in backwards.

## Strength

Test when the shape is final, once.

- Aim for a margin of 2. Write the load, the material and the walls beside the number, and call it a computer estimate.
- **Compare ideas by test.** A grid of ribs (2.41) beat an X-brace (1.59), which broke at the crossing.
- Round sharp inside corners. It took one lid from 1.97 to 2.37.
- For anything that flexes, such as a latch, check that it bends **and** that it survives. A pad added for strength made one latch too stiff to open.
- Walls and infill are part of the strength, so the README has to state them.

## Checks before you call it done

```
pip install -r tools/requirements.txt
python3 tools/check_print.py part.stl --layer 0.16      # turned as it prints, bottom at z = 0
python3 tools/check_print.py a.stl b.stl --assembly --gaps   # overlap and clearance between parts
python3 tools/check_print.py part.stl --section 20      # outer size and holes at that height
```

- FAIL means fix it, or say in the README which spots need supports.
- "N separate bodies" can be sealed pockets inside the part. Split the mesh and look at each volume: negative is a pocket and harmless if tiny, positive is a loose piece.
- "Watertight" does not catch walls that are inside out. Check that the volume is positive.
- One bad layer at one exact height is often a glitch. Test 0.02 mm above and below.
- Look at a render. Numbers don't show ugly.

## If you keep a 3D Builds page

- Read the live page before each update. The person may have changed values there.
- Limits seen: 512 files, 256 paths and 64 MB per update, 256 MB in all. Group small parts and share repeated meshes.
- It draws dark lines along sharp edges. For a textured part, show a lighter copy with creases rounded by about 0.15 mm, and never print from that copy.
- Open the view on what changed. A change inside a part is easy to miss.
