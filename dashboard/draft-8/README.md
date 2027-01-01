# Dashboard, draft 8

The dashboard drawn again, and for the first time what is behind and under it. 587 parts, modeled from photos and a phone scan of a car with its console and glove box out.

**Status:** in progress, **not printed and not test fitted.** Behind and under the dash, parts lie within about 2 mm of the photos that show them and about 5 mm against each other. The whole group can still shift by up to 3 cm, see below. Visible edges of the skin lie within about 2 to 5 mm of nine photos of a stock car; what is behind them is estimated. No ruler has been on this dash yet. Each `parts.csv` says how sure a part's place is.

**For show only, never print or use a copy:** the airbag parts (plain outside shapes) and the steel.

| Folder | What is in it | Parts |
|---|---|---|
| [skin](skin/) | the dash you see: pad, covers, vents, airbag lid, end panels, light switch, and what sits right behind them | 60 |
| [gauge-cluster](gauge-cluster/) | the instrument cluster in its place | 23 |
| [steel](steel/) | cross tube, tall supports, floor bracket, strut, body brackets, screws and welds | 72 |
| [control-units](control-units/) | ABS and traction control, cruise control, wiper unit, body computer, airbag control unit (outside shape), with plugs | 41 |
| [heater](heater/) | heater and air conditioning box, pipes, flaps, firewall mat, heater panel from behind with levers and cables | 99 |
| [dash-edge-and-glove-box](dash-edge-and-glove-box/) | lower lip of the dash, its clips, the leather underside, glove box frame and hardware, lower trim | 24 |
| [wiring](wiring/) | every harness wire that shows in the photos, plugs, tape, ties, antenna leads | 148 |
| [wiring-console-in](wiring-console-in/) | wires from the console's plugs to the harness, for a car with its console in. Ends measured, routes estimated | 18 |
| [wiring-console-out](wiring-console-out/) | the same plugs hanging loose, as photographed. Use one of these two folders, never both | 37 |
| [added-later](added-later/) | things that did not come from the factory: loose wires, crimps, taps, radio body, code reader | 65 |

Each folder has `stl/`, `step/`, `parts.csv` and a README. The largest skin parts and most thin wires have STL only. Axes are the [car model](../../m-coupe-master/)'s.

[all-parts.csv](all-parts.csv) lists the whole dashboard in one table: these parts and those of draft 7.2 that stay, 598 in all.

**New in the seventh stage, 1 January 2027.** 36 parts. Visible edges were read in two to seven photos with matched cameras.

- **Sunken panels beside the steering column:** the driver's cover has a panel 8 mm deep with rounded corners on each side. `aim_control_cover` and `fog_switch_cover` lie on their floors; they were flat and 40 mm off before. The frames behind them are hidden, so their shape is estimated.
- **Opening round the steering column:** was 10 mm off on the left and 25 mm too high on the right. It clears the column covers of [interior](../../interior/) 13.11.
- **Underside of both covers:** nearly flat; it was up to 12 mm too far back.
- **Side vents and window outlets:** redrawn. Left and right are not mirror images.
- **Light switch:** plate, knob and chrome ring redrawn.
- `steering_column_holder` moved with the column. `pedal_area_trim` is notched round the column tube and replaces the one in draft 7.2.
- Still touching: clips in their sockets, and the closed door's upper panel meets the driver's cover by less than 1 mm.

**Loading it into a car model:** parts replace those of [draft 7.2](../) with the same name (there with `dash_` in front for the skin). Take these out of draft 7.2, they were wrong or are drawn anew under other names: support_tube_old, support_bracket_left, support_bracket_right, support_bolts, relay_bracket, relay_carriers, relay_orange, relay_white, relay_violet, relay_blue, relay_grey, dash_cover_corner, dash_lower_closing, vent_wheels, vent_marks, vent_tabs, heater_control_drums, heater_control_label, center_gauge_bodies, center_gauge_bulb_holders and the eight `switch_*` parts of the console. Center gauges, panel, radio and console switches come from the [new center console](../../interior/draft-13/). Every other part of draft 7.2 stays: center and left ducts, seals, pedal trim.

**Open: the instrument cluster.** It moved 10 mm to the left and 3.5 mm up, read from two side photos. Two photos from behind read it 7 mm further left and 7 percent bigger.

**Open: the place of everything under the dash.** The scan that places it reads turned by about 2.4 degrees against older scans. Parts next to each other are good to about 5 mm, but the whole group can still shift by up to 3 cm.

Printed text and makers' lettering are left out: labels are blank.
