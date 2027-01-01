# Printing lessons

What the [console lid](../console-lid/) and its test pieces taught about printed parts.

Covers every version of the Z3 console storage lid from 22 to 29 December 2026, plus the test pieces printed for it.

How sure each lesson is:
- **Proven**: seen on a real print, or checked directly in the file or the slicer.
- **Computer**: comes from a simulation or a slice only. Nobody has tested it on a real part.
- **Guess**: fits what we saw, but nothing confirms it.
- **Pending**: 0.7.9 printed well overall, but nobody has reported on this detail yet.

## The ten that matter most
1. Print a thin fit frame before the full part (Proven).
2. Preheat for ASA, for one to two hours, small parts included (Proven that a cool start lifts corners).
3. Paint supports only where they're needed. Automatic supports added 17 to 32 g; painted ones took 4 g (Proven).
4. Read the support grams and look at the first layer in Bambu Studio before every print. One lid file had the right shape but had lost its painted supports and brim tabs, without any warning. How it lost them isn't known (Proven).
5. No tight texture on a face that prints facing up (Proven, sample 22).
6. On a textured face that lies on the plate, count the separate pieces in the first layer. The lid had 1,432. Joined into one sheet, it printed without trouble (Proven on 0.7.9).
7. After every shape change, subtract the smooth outer body and look at what sticks out (Proven, the rear corner sliver).
8. When you lean, move or reshape a rib, draw its edges again from every side. The curved rib was a design mistake, not warping (Proven).
9. Don't let one long rib run level in the print, all in the same few layers. It cools as one bar and pulls the ends of a long ASA part sideways. That is the likely cause of the lid's horizontal line (Computer, and it fits the photos). No print has shown a fix yet, so don't say "fixed" (see "The horizontal line").
10. Every changed print file gets its own version number, and settings-only changes count (the owner's rule).

## Every version
| Version | What changed | Result |
|---|---|---|
| First draft, 22 Dec | Whole new lid, 229 mm long from the scan | Not printed. In simulation the latch needed about 15 kg to open, so it got a springy tab with a slit on each side (about 2 kg) |
| Test frame 1, matte PLA, 0.08 mm, 1 h 53 | Outline, hinge ends and latch only, 229 mm | "almost perfect!" Hinge, rings and latch fit. A little too long, and the corners too sharp |
| Shortened lid, 22 Dec | 226.4 mm long, rounder edges and corners, measured from photos of the frame in place | Not printed |
| 0.4.0 | Grid of ribs, 9 walls instead of 6 | Not printed. 32 g of tree supports in Bambu Studio |
| 0.5.0 | 45° braces under the long rib and hinge wall | Test frame 2 in ASA first: "test was great". Then printed at 0.20 mm, 6 h 11, 148 g with about 21 g of trees, 8 mm brim: "almost perfect". Horizontal lines about halfway up, rough latch tip, ragged arrow, brim to clean off |
| 0.6.0 | Long rib leaned 45°, new latch tip and arrow, fine grain on top | Not printed. Sliver sticking out of the rear passenger corner; it was in 0.5.0 too |
| 0.6.1 | Sliver removed. A second file, also called 0.6.1, had fewer supports | Not printed. Two files with one name: "well then that's different isnt it". The brim tabs were missing in Bambu Studio |
| 0.7.1 | Same shape, 0.16 mm layers, painted supports, two brim tabs that work | Printed 27 Dec, 8 h, 134 g with 4.1 g support. Stayed flat with two tabs only. "1 horizontal line and the main rib is curved"; the hinge edge looked stringy in the photo; the grain on top was a surprise, then "keep the grain" |
| 0.7.2 | 0.7.1 at 0.12 mm | Not printed: 10 h 21 against 8 h |
| 0.7.3 | Straight rib, sloped hinge edge | On hold, not printed: the rib let go of the top along its whole length in one layer |
| 0.7.4 | Rib blends into the top over many layers, two inside corners rounded | Design only |
| 0.7.6, 0.7.7 | Texture choices for the top, then matched to the printed sample tiles | Design only |
| 0.7.8 | Texture on every outside face | Design only |
| 0.7.9 | Leather as on sample 16, hinge side smooth, plate side joined into one sheet | Printed 28 to 29 Dec after about an hour of preheat, 137 g with 4 g support, 12 h 26 by Bambu Studio. The owner: "This came out great", and then "the line is still there" |

## Tests and samples
| Test | Result |
|---|---|
| Line test tube, 45 x 20 x 50 mm, ASA, 27 Dec | Faint lines 30.8 and 9.6 mm up, on one side only, with a small torn gap. "I cannot break this thing with my hands"; "really close to the right size" |
| Sample tiles 1 to 13, ASA, started in a cool chamber on purpose, 27 Dec | "the corners lifted up bigly". Favorites and rejects are in `../texture-library/README.md` |
| Curved shapes and flat tile 22, ASA, about 2 h preheat, 28 Dec | "no lines; looks great", but "22 flat failed" |

## The horizontal line: the long rib pulls the lid out of shape as it cools
**Closed for the lid, 29 Dec.** The owner: "im not printing it again". 0.7.9 is the last printed lid, and nothing below was tried on a print. It is kept for other long ASA parts with ribs.

Rewritten 29 Dec after the owner's four photos of 0.7.9. Older notes called it a mark, a flow gap, a height-screw fault or a rib shadow.

**Seen**
- 0.7.9: a dark gap at the lid's **rear** end, 39.5 to 40 mm from the latch edge (the owner), fading out by the middle. A fingernail catches in it. It crosses the end wall and several inner ribs at one height. The owner: "it's only happening on the far side away from the camera in the printer", which is the printer's right side.
- The end wall's straight edge has a wave (the owner: "a wave/notch/ thingy"). Measured in the photo, using the owner's 39.5 to 40 mm as the scale: about 0.4 mm outward up to 38 mm, then about 0.5 mm back inward by 47 mm, steepest at 39 to 41 mm. The model's edge is dead straight there. Accuracy about 0.1 mm.
- 0.7.1: one thin level line 40 to 41 mm up, apparently at the same end. 0.5.0: several lines close together over the whole length, darkest at the rear. The tube and the shapes plate: nothing at 40 mm.

**Why it isn't a skipped step:** a skip shifts everything above it, in one layer and over the whole length. This builds up gradually, comes back, and fades toward the middle.

**Likely cause (Computer, fits the photos)**
- The long rib prints at 30 to 46 mm, all along the lid. It cools as one long bar on the open side and bends the lid sideways, so the ends move. Above it that pull stops and the ends swing back. The layers give way where the swing is steepest.
- We simulated the cooling in 2 mm slabs (a small script, 0.5% shrinkage, nothing tuned to the photo). Rear end, still on the plate:

| Rib | Peak | Swing back | Steepest 4 mm |
|---|---|---|---|
| As printed | 0.14 mm at 33 mm | down to 0.03 at 47 mm | 0.045 mm |
| No long rib | 0.09 mm at 41 mm | none | 0.007 mm |
| Long rib cut once in each bay | 0.09 mm at 35 mm | almost none | 0.009 mm |
| Zigzag rib, 45 degrees, same depth | 0.09 mm at 41 mm | none | 0.006 mm |

- What fits: the height, the direction, and the fade toward the middle. What doesn't: the simulated swing is only about a quarter of the real one, and the simulation shows a bigger wave at the dash end, where the owner sees no line. Something else adds to it at that end or on that side of the printer.
- Likely helpers: the part fan (Generic ASA: 10% always, 80% on overhangs; the rib's underside hangs from 30 to 44 mm, about 180 mm of wall per layer against 33 below it) and a cool chamber (39 °C). Prusa says fan off for ABS; Polymaker says little or none for bigger ABS and ASA parts; people on Bambu's forum report better ASA from about 45 °C.

**Untried ideas for the next long ASA part with ribs (Guess: not drawn, not printed)**
1. Zigzag rib instead of the level one, so that each layer holds only short bits of it. **Its strength isn't checked.** Without any long rib the 0.7 lid dropped from 1.85 to 1.49 in the 20 kg elbow test, so test the zigzag before anything else.
2. Part fan off, about 20% on overhangs. Chamber about 45 °C before starting, door shut until cool, dry spool.
3. If a line shows up, turn the part end for end on the next print. Same end of the part again = its shape. Same side of the printer again = the printer.

**Testing it:** use the full length. The bending grows with length, so a short piece would come out clean and prove nothing.

**The printed 0.7.9:** the strength numbers assume a whole lid. They don't count for this one until we know how deep the gap goes.


## Fit
- **Proven.** The scan gave 229 mm, a guess by eye gave 210, and the right length was 226.4. Only the printed frame settled it. A frame costs one to two hours; the lid costs 6 to 12.
- **Proven.** A phone scan was good for overall size (coins in it measured within 0.2 mm) but not for small details. Use calipers for pins, pegs and the latch.
- **Proven.** Make the frame at the final length and corners. The saved frame was still the old 229 mm when the ASA test came up.
- **Our mistake.** The scan covered the console, not the old lid, so our tab sits a little off from the original (within about 4 mm). When something must be a replica, photograph the original straight on with a ruler or the sizing sheet before drawing.

## Supports, brim and cleanup
- **Proven.** Our own support estimates were wrong twice ("a few small supports" was 32 g; "170 mm²" still gave 21 g). Only believe Bambu Studio's number.
- **Proven.** Tree supports set to manual, painted under the latch tip, the hinge pegs and the hinge posts: 4 g.
- **Proven.** Two round brim tabs on the hidden bottom edge held the 226 mm lid flat with a preheated chamber. No brim on edges people see.
- **Seen once.** With the supports gone, the unsupported hinge edge looked stringy. It has a slope now. Pending.
- **Proven.** A face that rests on supports comes out rough. Keep working faces, such as a latch tooth, off them, or shape them down to a narrow tip.
- Not used: acetone vapor (can warp thin parts and soften the grain) and ironing (only works on level faces that point up).

## Strength and the latch (computer only)
- 9 walls and 40% infill are part of the strength. Don't drop them to save time.
- A grid of ribs beat an X-brace (2.41 against 1.59, target 2). The X was stiffer but broke at the crossing. Test ideas like this, don't bet on them.
- Rounding two sharp inside corners took the elbow estimate from 1.97 to 2.37.
- Anything cut into a part that bends weakens it: the badge took the latch from 2.93 to 1.17. The first fix, a pad behind it, made the latch too stiff to open. Check both strength and bending after each change there.
- Texture takes thickness away: the first full texture brought the elbow estimate down to about 1.7. Give the wall that thickness back on the inside.
- 0.7.9: about 20 kg on one elbow with a margin of 2. 49 kg is about where it would break.

## Texture
- **Proven.** Standing leather with a grain of about 1.2 to 1.3 mm is the one the owner likes. 2.3 mm is "too coarse". Diamond is "practically sandpaper".
- **Proven.** Leather, stipple, pebble, flow and web hide layer steps on gently curved tops. Smooth and hammered don't.
- **Proven.** Fuzzy skin only works on walls that stand upright in the print. Ironing only works on level faces that point up. For everything else, model the texture.
- **Computer.** Measure the depth on the model and compare it with the printed sample. Ours was 20 to 25% too shallow twice.
- **Proven.** Say it before the print when the finish will look different. The grain on 0.7.1 came as a surprise after 8 hours.

## Print files
- **Proven.** Brim tabs written into a 3MF by hand disappear without a message unless the mesh is centered in height, the height sits in the plate's item, and each tab point lies just below the bed (−height/2 − 0.02).
- **Proven.** "Separate bodies" in a mesh check can be sealed pockets inside the part, not loose pieces. The sign of the volume tells: 0.7.9 has 158 negative ones, 13 mm³ in all out of 136,000, left where the leather joins the lid. Harmless. A positive one would be a loose piece.
- **Proven.** A file made from an older one keeps the old title. The shapes plate showed up on the printer as "lid_0.7.1".
- **Proven.** PrusaSlicer's hours don't predict Bambu Studio's, and no single factor fixes that: 14 h 53 against about 8 h for the lid without modeled texture, 17 h 46 against 12 h 26 with leather, 8 h 47 against 10 h for the shapes plate. Its grams are close.
- **Proven.** 0.12 mm layers added over two hours. 0.16 mm with slow outer walls (60 mm/s) was the better deal.

## Working habits
- "Fixed" is a word for after the print. Before it, say "should".
- A dark, angled photo can't show that a part is clean. We called the tube clean and it wasn't. Ask for a close-up, or a photo straight down on the sizing sheet, which gave the line's height to a fraction of a millimeter.
- Look at the part in the photo before naming a cause. The curved rib looked like warping but matched the drawing.
- Plan a timed start around someone being there.

## 0.7.9: what we know
- The owner, 29 Dec: "This came out great". That covers the lid as a whole.
- Conditions: chamber 39 °C after an hour of bed heating (the owner's reading), all fans off at layer 2, AMS humidity D or E (E is the dampest). No pause or warning at any check up to 9:18 PM, layer 242 of 523. After that nobody was watching.
- The joined leather on the plate side held for the whole print, with two round brim tabs.
- The owner, 29 Dec, a minute later: "the line is still there". Good print overall, line not fixed.
- The line is an open-looking split at the rear end, 39.5 to 40 mm from the latch edge (the owner's measurement and photo).
- The owner, 29 Dec: "im not printing it again". No redesign, test piece or print file for the lid unless the owner asks. How deep the gap goes was never checked.
- Not reported yet: the smooth hinge side, the sloped hinge edge, the straight rib, latch feel and fit in the car.

## Window switch brace 0.8 (printed 29 Dec 2026, dry fitted 30 Dec)
- **Proven.** Check every jig and tool against all its neighbors in the car, not only against the part it holds. The setting tool's plate was 26 mm wide and only 23 to 24 mm were free beside the hole, so it could not lie flat.
- **Proven.** Repair parts must not rely on the feature that breaks. The brace took its place from a factory wall that had torn away. Take the place from something that is still there on every car, such as the hole's edge and the trim's top.
- **Proven.** A jig that can go in the wrong way round will. Give it a key or an arrow.
- **Proven.** The switch fits the 0.8 brace as drawn (0.6 mm under it, 1.3 mm beside it), solid ASA with a 5 mm brim, no supports.
