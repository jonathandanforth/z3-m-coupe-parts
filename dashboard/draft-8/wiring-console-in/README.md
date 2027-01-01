# Dashboard draft 8: Wiring behind the center console, plugged in

18 parts in `stl/`, 0 of them also in `step/`. Shared car axes: mm, zero on the ground, centerline, under the front axle; +Y rearward, +Z up, +X the car's left.

`parts.csv` lists every part with its title, the id in the catalog of photographed parts, how it is held, how sure its place is, color and size.

- Use this folder for a car with its console in, and `wiring-console-out` for one with the console taken out, never both.
- The 62 wire ends at the plugs are taken from the center console ([interior/draft-13/wiring.csv](../../../interior/draft-13/wiring.csv): plug, pin, color, size, use, from BMW's 1999 wiring manual and the photos). This folder carries the wires on from there to the harness behind the dash (`harness_dash_left`).
- The way the wires take is estimated: found by a search for the shortest run that keeps clear of everything else.
- Places come from matched cameras of up to five photos of the owner's car (31 December 2026), lens bend taken out, lined up with a phone LiDAR scan. Outlines lie within about 2 mm of the photos where a photo shows them. Scan to car: about 5 mm.
- 18 parts are marked estimated: hidden, or seen in one photo only.
- Where the `note` column says so, the mesh has small clearances cut where it touches a neighbor, and the STEP file is the part before those cuts.
- Parts of the airbag system are outside shapes for looks only.
- No 3MF files: the owner has not asked for them. Have someone qualified check any steel, brake, steering or airbag related part before real use.
- Printed text and makers' lettering are left out: labels are blank.
