# Console lid

Replacement for the side-hinged lid over the center console storage box, behind the hazard switch. It reuses the car's own hinge rod and two rubber rings.

![Overview](images/overview.png)
![Underside](images/underside.png)

## BMW part numbers

None found for the lid alone. BMW's parts list has no separate entry for it. The storage box under it is probably the "front storing partition", 51168119624 (51 16 8 119 624), which is [in the catalog](../console-tray-front/).

## Versions

- **0.8.0 (current):** the default surface is now satin, and the inside is redrawn. The long rib is straight, a hidden tapering fillet joins it to the top gradually, and the two long braces start in 7 mm curves. The size, hinge and latch are the same as 0.5.0. **Not printed yet**, and there is no print file so far. Files: [STEP](cad/console-lid.step), [STL](cad/console-lid.stl), [source](source/lid/).
- **0.5.0:** printed in ASA and in use in a car. It has faint horizontal lines about halfway up and a rough latch tip. Files: [3MF](print/console-lid-0.5.0.3mf), [STEP](cad/console-lid-0.5.0.step), [STL](cad/console-lid-0.5.0.stl), [source](source/lid-0.5.0/).

## Satin surface

Satin was the favorite to touch among 13 printed samples. It is a print setting, not a modeled pattern, so the lid's outside is smooth in the files. The slicer has to be set for it:

| Setting | Value |
|---|---|
| Layer height | 0.16 mm |
| Outer wall speed | 60 mm/s |
| Fuzzy skin | off |
| Ironing | top surfaces, flow 10%, spacing 0.15 mm, 30 mm/s |

Ironing only works on faces that point up while printing. The lid prints standing on its latch side, so only the hinge edge is ironed. The big top gets even 0.16 mm layer lines, about as fine as the 0.15 mm ironing lines on the sample. That should look and feel close to it, but the lid hasn't been printed this way yet.

## Printing

- **Orientation:** standing on its latch side, open side facing sideways
- **Material:** ASA. PETG works for a trial but may soften in a hot car. Don't use PLA.
- **Settings:** 9 walls, 40% infill. The strength estimate depends on both.
- **Preheat:** leave the closed printer at a bed temperature of 100 °C for 1 to 2 hours before printing ASA. From a cool start, the corners of test pieces lifted.
- **Supports:** tree supports, painted only under the latch tongue, the two pegs and the hinge posts
- **Brim:** two round tabs on the hidden bottom edge
- **Size:** 226.4 x 84.4 x 29 mm, about 137 g before supports

**Known problem:** every full-length lid printed so far has a line about 40 mm up, at the height of the long rib. A later test print had an open-looking gap there at its rear end. The likely cause is that rib cooling as one long bar, but that isn't proven, and 0.8.0 still has the rib. [line-test-1.3mf](print/line-test-1.3mf) is a small tube for checking the printer itself.

Print the test frame and check card first (`print/test-frame.3mf`, `print/check-card.3mf`) to confirm the fit on your console.

## Key sizes

| Size | Value | From |
|---|---|---|
| Hinge rod | 3.11 mm | calipers |
| Rod sleeve | 6.32 mm | calipers |
| Peg head / stem | 7 / 3.7 mm | measured |
| Latch bar / tooth | 2 / 1 mm | measured |
| Length | 226.4 mm | scan, photos and test fit, about ±1 mm |
| Top edge rounding | 5.6 mm | photos of the original |

## Strength

Computer estimates only, in ASA. Nothing has been load tested.

| | 20 kg elbow on the middle | 20 N latch press |
|---|---|---|
| 0.8.0 | about 2.4x margin | about 2.9x |
| 0.5.0 | about 2.15x | about 3.0x |

The 0.8.0 figures were worked out for this shape before the layer height was set to 0.16 mm. They are rough and don't count a gap like the one above. A print with weak layer bonding could crack at much lower loads.

It is a lid, not an armrest. Don't push yourself up on it.
