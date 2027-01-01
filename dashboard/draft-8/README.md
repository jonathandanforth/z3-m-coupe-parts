# Dashboard, draft 8

The dashboard drawn again, and for the first time what is behind and under it. 515 parts, modeled from photos and a phone scan of a car with its console and glove box out.

**Status:** in progress, **not printed and not test fitted.** Behind and under the dash, parts lie within about 2 mm of the photos that show them and about 5 mm against each other. The whole group can still shift by up to 3 cm, see below. The skin is less sure, about 5 to 10 mm. Each `parts.csv` says how sure a part's place is.

**For show only, never print or use a copy:** the airbag parts (plain outside shapes) and the steel.

| Folder | What is in it | Parts |
|---|---|---|
| [skin](skin/) | the dash you see: pad, covers, vents, ducts, glove box lid | 33 |
| [steel](steel/) | cross tube, tall supports, floor bracket, strut, body brackets, screws and welds | 71 |
| [control-units](control-units/) | ABS and traction control, cruise control, wiper unit, body computer, airbag control unit (outside shape), with plugs | 40 |
| [heater](heater/) | heater and air conditioning box, pipes, flaps, firewall mat, heater panel from behind with levers and cables | 90 |
| [dash-edge-and-glove-box](dash-edge-and-glove-box/) | lower lip of the dash, its clips, the leather underside, glove box frame and hardware, lower trim | 21 |
| [wiring](wiring/) | every harness wire that shows in the photos, plugs, tape, ties, antenna leads | 139 |
| [wiring-console-in](wiring-console-in/) | wires from the console's plugs to the harness, for a car with its console in. Ends measured, routes estimated | 18 |
| [wiring-console-out](wiring-console-out/) | the same plugs hanging loose, as photographed. Use one of these two folders, never both | 37 |
| [center-stack-additions](center-stack-additions/) | dial plates of the three center gauges | 1 |
| [added-later](added-later/) | things that did not come from the factory: loose wires, crimps, taps, radio body, code reader | 65 |

Each folder has `stl/`, `step/`, `parts.csv` and a README. The ten largest skin parts and most thin wires have STL only. Axes are the [car model](../../m-coupe-master/)'s.

[all-parts.csv](all-parts.csv) lists the whole dashboard in one table: these parts and those of draft 7.2 that stay, 564 in all.

**Loading it into a car model:** parts replace those of [draft 7.2](../) with the same name (there with `dash_` in front for the skin). Take these out of draft 7.2, they were wrong or are drawn anew under other names: support_tube_old, support_bracket_left, support_bracket_right, support_bolts, relay_bracket, relay_carriers, relay_orange, relay_white, relay_violet, relay_blue, relay_grey, dash_cover_corner, dash_lower_closing, heater_control_drums, heater_control_label, center_gauge_bodies, center_gauge_bulb_holders and the eight `switch_*` parts of the console. Center gauges, panel, radio and console switches come from the [new center console](../../interior/draft-13/). Every other part of draft 7.2 stays: instrument cluster, left side.

**Open: the place of everything under the dash.** The scan that places it reads turned by about 2.4 degrees against older scans. Parts next to each other are good to about 5 mm, but the whole group can still shift by up to 3 cm.

Printed text and makers' lettering are left out: labels are blank.
