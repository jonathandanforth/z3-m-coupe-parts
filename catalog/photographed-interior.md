# Interior parts seen with the console and glove box out

Every separate part that could be told apart in the owner's photos and scans of a 1999 M Coupe, taken on December 31, 2026 with the center console and glove box removed. 276 entries: 260 from the factory and 16 added later or not known. Parts marked "not in a photo" were described by the owner or follow from a hole or a pair. Metal, electrical, rubber and safety parts are included, unlike in the [printable catalog](README.md).

The photos are not published here. [photographed-interior.csv](photographed-interior.csv) has one row per part with more detail: material, what it connects to, where the size comes from, and what the identification rests on.

## How to read it

- **Confirmed** (31): the number or name is printed on the part, or BMW's own drawing, wiring manual or product photo shows the same thing in the same place. "Number likely" means the part is certain and the exact version is not.
- **Likely** (85): the kind of part and its place match BMW's list, but no number could be read.
- **No number** (136): what the part is and does is clear, but BMW sells it only inside a larger part, or no number was found.
- **Unidentified** (24): seen and described, with its job or its owner unclear. Words such as "possibly" mark an idea to check.
- **Size:** `scanned` comes from a phone scan and can be a few percent off. `catalog` is BMW's figure. `estimated` is from photos. "Not measured" means just that.
- **Model:** `draft` is in the drafts of the [dashboard](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/drafts/dashboard) or [interior](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/drafts/interior). `none` has no model yet: 173 of them. `draft, needs redrawing` means these photos proved the draft wrong: 22 of them.
- "Left" and "right" are as seen from the driver's seat. This is a left-hand-drive car.

## Sources

- [BMW's wiring manual for the 1999 Z3](https://www.porterbility.co.uk/Files/PDF/e36z3_98.pdf) (PDF, 7 MB): the location photos from page 285 name the control units and plugs behind the glove box, and the chart from page 253 gives pins and colors.
- [BMW parts diagrams for the 1999 M Coupe](https://www.bmwpartsdeal.com/1999-bmw-z3_m-coupe_e36-parts.html): part numbers, build dates and fastener sizes.
- [BMW repair instructions for the M Coupe](https://workshop-manuals.com/bmw/3_series_e36/m_coupe_s52_coupe/2_repair_instructions/51__body_equipment_(coupe)/): how the airbag lid and its plug are fixed.

They are linked, not copied.

## Steel structure behind the dash

The cross tube carries the dash and the passenger airbag. Two tall steel supports hold it, one each side of the glove box opening. The left support stands on a Z-shaped bracket bolted to the transmission tunnel, the right one on a bracket that is part of the body.

| Id | Part | What it does | Held by | BMW number | Sure? | Size | Model |
|---|---|---|---|---|---|---|---|
| S01 | Cross tube behind the dash | Backbone of the dash. Carries the passenger airbag and ties the dash to the two tall supports | 4 M8 x 16 hex bolts into the supports | 51458410024 | Confirmed | about 36 to 38 mm across, estimated from photos; the two bolts sit 198 mm apart, estimated; bolts M8 x 16 catalog | draft, needs redrawing |
| S02 | M8 bolt of the cross tube, zinc-yellow, hex (2 seen of 4) | Holds the cross tube to its supports | Threads into nuts on the supports | 07119904279 | Likely | M8 x 16 catalog | draft |
| S03 | Tall dash support, left of the glove box opening | Carries the dash and the inner end of the glove box frame | Bolts at the foot, 2 visible; top bolts to the cross tube | 51458400255 | Confirmed | foot about 72 mm wide, scanned | none |
| S04 | Tall dash support, right of the glove box opening | Carries the dash beside the door and the outer end of the glove box frame | Bolt at the foot through the yellow body bracket |  | No number | foot about 50 mm wide, scanned | none |
| S05 | Lower bracket, Z-shaped with a foot, left | Ties the left support to the transmission tunnel | 2 bolts at the support, 1 to 2 bolts at the tunnel foot | 51458398095 | Likely | about 164 mm long with a 95 mm drop, scanned | draft, needs redrawing |
| S06 | Bolts with washer at the bracket joints (3 or more) | Join support, bracket and tunnel | Threads into weld nuts | 07119904459 | Likely | M6 x 12 catalog | none |
| S07 | Spring nut clips on the dash edge (3 or more) | Gives a screw something to bite in thin metal or plastic | Pushed onto the edge | 07146988451 | Likely | not measured | draft |
| S08 | Welded plates and tabs of the cross tube (3 seen) | Seats for the supports and the airbag | Welded | part of S01 | No number | not measured | none |
| S09 | Radio support behind the center opening | Holds the back of the radio and braces the dash center | Screws | 51458398835 | Likely | not measured | none |
| S10 | Dash lower edge frame with slots | Edge the glove box frame and trim hang on | Part of the dash | part of the dash | No number | not measured | draft |
| S11 | Ribbed grey-white strut behind the control unit harness | Steadies something behind the control units. Which part is not proven | 1 hex bolt at its top |  | Unidentified | about 45 mm wide and 55 mm high where visible, scanned | none |
| S12 | Foot plate of the left support | Seat for the bolt to the lower bracket | 2 spot welds | part of S03 | No number | 50 x 28 mm, scanned | none |
| S13 | Dark hex bolts at the support feet (2) | Hold the left support to bracket S05 and the right support to body bracket B01 | Through both plates |  | No number | not measured | none |
| S14 | Folded clips over the cross tube lugs (2) | Spread the load of the cross tube bolts | Under the bolt head |  | No number | not measured | none |
| S15 | Brown end bracket of the cross tube at the right door post | Carries the outer end of the cross tube | 1 large bolt |  | No number | not measured | none |
| S16 | Second brown bracket with a socket-head bolt, upper right | Unknown. Near the end of the cross tube | 1 socket-head bolt in a large hole |  | Unidentified | not measured | none |
| S17 | Upright strip from the tunnel to the dash | Supports the dash center from the tunnel | Nut at the tunnel, screws at the top | 51458398751 | Likely | about 200 mm high and 20 mm wide, scanned | draft, needs redrawing |
| S18 | Yellow cable clip on that strip | Holds a cable or plug to the strip | Pushed into a hole |  | No number | not measured | none |
| S19 | Cross plate with a long pressed ridge, driver side | Unknown. Possibly the steering column or pedal support | 1 large plated bolt, B04 |  | Unidentified | not measured | none |
| S20 | Screw with square clip at the left dash corner | Fixes the dash edge to the left support | Clip nut |  | No number | not measured | none |
| S21 | White steel angle pieces above the cross tube (2) | Unknown. May belong to the airbag mounting | Not visible |  | Unidentified | not measured | none |
| S22 | Small steel tab under the dash edge | Unknown. Possibly a stop or catch for the glove box | Not visible |  | Unidentified | not measured | none |

## Passenger airbag connection

**Do not unplug, probe or cut anything here.** The orange plug fires the airbag. None of these parts may be printed or remade for use. They are listed so that the record is complete. They come off only when a trained person removes the airbag, with the battery disconnected.

| Id | Part | What it does | Held by | BMW number | Sure? | Size | Model |
|---|---|---|---|---|---|---|---|
| G01 | Passenger airbag igniter plug | Carries the firing signal to the passenger airbag | Strapped to the cross tube with a cable tie | X782 in the wiring diagram | Confirmed | not measured | none |
| G02 | Cable tie round the airbag plug | Keeps the airbag plug from moving. BMW's manual says to cut it only when removing the airbag | Ratchet tie | 61131377134 or 61138377065 | Likely | 4.8 mm wide, 292 or 300 mm long, catalog | none |
| G03 | Retaining strap of the airbag lid | Keeps the lid attached when the airbag opens | 2 screws with washers on the cross tube | part of 51458401073 | Likely | not measured | none |
| G04 | Screws of the lid strap (2) | Clamp the strap | Thread into the cross tube tabs |  | No number | not measured | none |
| G05 | Passenger airbag module (1, not in view) | Passenger airbag | Bolted to the cross tube | 72128411479 till 4/1999, 72128412925 after | Likely | not measured | draft |
| G06 | Airbag lid in the dash top | Opens along a hidden seam when the airbag fires | Clips, plus the strap G03 | 51458401073 | Likely | not measured | draft |
| G07 | Airbag harness | Joins the airbag control unit to the airbags and belt tensioners | Plug at the unit | part of the main harness | Likely | not measured | none |

## Control units behind the glove box

Four computers sit on a shelf behind the glove box. From the tunnel outward: the brake and traction computer, then the cruise control with the wiper unit above it, and the body computer across the back. The airbag computer, E17, sits apart from them on the transmission tunnel. It is a safety part: display models only.

| Id | Part | What it does | Held by | BMW number | Sure? | Size | Model |
|---|---|---|---|---|---|---|---|
| E01 | ABS and ASC control unit | Controls the anti-lock brakes and the traction control | Screws to a metal plate; 1 screw seen at the left ear | 34521090976 | Confirmed | 133 x 118 mm as visible from above, scanned; label 67 x 58 mm, scanned | none |
| E02 | 83-pin plug of the ABS and ASC unit | Connects the unit to the main harness | Hooks at one end, locked by lever E03, 1 screw | 61138373306 | Likely | about 145 mm long and 33 mm high, scanned | none |
| E03 | Locking bar of that plug | Pulls the plug in and locks it | Slides in the plug housing | part of the plug | No number | about 16 mm wide, scanned | none |
| E04 | [Cover cap of that plug](../abs-connector-cap/) | Covers the wires where they enter the plug | Snaps and 1 screw | 61138373308 | Likely | about 145 mm long, scanned | none |
| E05 | Screws of the control unit (1 seen of 3) | Hold the unit to its plate | Threads | 07119920144 | Likely | M5 x 16 catalog | none |
| E06 | Mounting plate under the control unit | Carries the ABS and ASC unit | Screws, and hooks into the left bracket | 61358400742 | Likely | not measured | none |
| E07 | Cruise control unit | Holds the set speed by moving the throttle | Clipped in the black holder E12 | 65718369027 | Confirmed, number likely | about 63 mm wide where visible, scanned | none |
| E08 | 15-pin plug of the cruise control unit | Connects the cruise control unit | White slide pulls it in and locks it |  | Likely | not measured | none |
| E09 | Wiper and washer control unit | Times the wipers and the washer pump | Sits in the holder behind the cruise unit | 61358366381 | Confirmed, number likely | not measured | none |
| E10 | 15-pin plug of the wiper unit | Connects the wiper unit | Push fit with latch | X285 in the wiring diagram | Confirmed | about 60 mm wide and 23 mm high, scanned | none |
| E11 | Body computer, called ZKE IV or basic module 4 | Runs the interior light, central locking, windows and alarm | Clipped or screwed above the other units | 61358369482 till 10/1998, then 61358387528 | Confirmed, number likely | not measured | none |
| E12 | [Holder for the control units](../control-unit-support/) | Holds the cruise and wiper units | Clips and screws to the body brackets | 61131387775 | Likely | not measured | none |
| E13 | Large black plug of the body computer | Power feeds and motor outputs of the body computer | Latch | X13252, 15 pins, probably | Likely | not measured | none |
| E14 | Purple plug of the body computer | Signals of the body computer | White slide locks it | X13253, 26 pins, probably | Likely | about 27 mm wide where visible, scanned | none |
| E15 | Green plug of the body computer | Signals of the body computer | White slide locks it | X13254, 26 pins | Confirmed | not measured | none |
| E16 | [Plug bracket beside the control unit holder](../control-unit-support/) | Parks plugs beside the holder | Clips to the holder | 61131387189 | Likely | not measured | none |
| E17 | Airbag control unit on the tunnel | Senses a crash and fires the airbags | Screws to the tunnel | 65778374799 | Confirmed | about 122 x 95 mm, scanned | none |
| E18 | Screws of the airbag control unit (3 seen) | Hold the unit and its direction of travel | Thread into plate B08 |  | No number | not measured | none |
| E19 | Labels of the airbag control unit (2) | Warning and part number | Glued |  | No number | not measured | none |
| E20 | Black cover over the cruise control unit | Guards and holds the unit | Tongues snap over the unit | part of E12, probably | Likely | not measured | none |
| E21 | Screw in the plug cap of the ABS and ASC unit | Holds the cap on the plug | Threads into the plug |  | No number | not measured | none |

## Heater and air conditioning

One black housing in the middle of the car holds the heater, the cooling coil and the fan. Three knobs pull thin cables that turn flaps inside it.

| Id | Part | What it does | Held by | BMW number | Sure? | Size | Model |
|---|---|---|---|---|---|---|---|
| H01 | Heater and air conditioning housing | Holds the heater core, evaporator, blower and air flaps | Screws and nuts to the firewall | 64518398742 till 12/1999 | Confirmed | not measured | draft |
| H02 | White maker's label on the housing | Names the maker and version | Glued |  | No number | 62 x 39 mm, scanned | none |
| H03 | Yellow warning label on the housing | Probably a refrigerant or service warning | Glued |  | Likely | not measured | none |
| H04 | Red flap lever at the end of the housing | Turns a flap shaft in the housing | Snaps on the shaft | in set 64518398743 | Likely | not measured | draft |
| H05 | [Evaporator cover, lower front of the housing](../evaporator-cover/) | Closes the evaporator chamber. Clear plastic film and a seal at its edge | Clips and screws | 64111376851 | Likely | not measured | draft |
| H06 | Seal of the evaporator cover | Stops air and water leaks | Pressed into a groove | 64111374109 | Likely | 1500 mm long catalog | none |
| H07 | Clear film or cup over the lower housing | Unknown. Possibly a cover over the blower resistor or a flap motor | Not visible |  | Unidentified | not measured | none |
| H08 | Aluminum heater and air conditioning pipes (2) | Carry coolant to the heater or refrigerant to the evaporator | Flange and clamps | 64538397714 or 64508381190 or 64538398747 | Likely | not measured | draft |
| H09 | [Black air duct over the cross tube](../dash-air-ducts/) | Takes air to the passenger side vent | Push fit and spring nuts | in set 51458398109 | Likely | not measured | draft |
| H10 | [Center air vent](../center-vent/) | Aims and closes the center air | Clips and screws | 64228397713 | Confirmed | about 165 x 100 x 125 mm for the whole unit, scanned; 260 mm wide in an older photo estimate, so measure it | draft |
| H11 | [Passenger side air vent](../side-vent/) | Aims and closes the side air | Clips | 64228397716 | Confirmed | 130 x 95 mm face, estimated from another photo set | draft |
| H12 | [Heater control panel](../heater-control-panel/) | Front of the heater controls | Screws behind the gauge panel | 64118398898 | Confirmed | knob pitch 65.2 mm, from another panel's photo | draft |
| H13 | [Base plate of the heater controls](../heater-control-panel/) | Turns the knobs' movement into cable movement | Screws to the panel | 64118398937 | Likely | not measured | draft |
| H14 | Red and yellow levers on the base plate (2 or more) | Pull the cables | Snap in | part of H13 | Likely | not measured | draft |
| H15 | Blower switch | Sets the fan speed in four steps | Clips to the base plate | 61311376908 or 61311381201 | Likely | not measured | draft |
| H16 | Knob shafts of the heater controls (3) | Carry the knobs | Push fit for the knobs | part of H13 and H15 | No number | shafts 63 mm apart, scanned; 65.2 mm in a photo of another panel | draft |
| H17 | Control cables of the heater (3) | Move the temperature, windshield and footwell flaps | Clamps at both ends | 64118397721, 64118397723, 64518397725 | Likely | not measured | draft |
| H18 | Clamps of the control cables (3) | Hold the cable sheath | Snap on | 64111367615 | Likely | not measured | draft |
| H19 | Lamp of the heater panel | Lights the panel print | Quarter turn | 61138353797 | Likely | not measured | draft |
| H20 | Yellow label on the heater panel edge | Part label | Glued |  | No number | not measured | draft |
| H21 | Heater harness with its plugs | Feeds the blower, switch, valve and lamp | Plugs | 61118407194 | Likely | not measured | none |
| H22 | Round mesh grille beside the housing | Unknown. Possibly the footwell loudspeaker or an air intake | Not visible |  | Unidentified | not measured | none |
| H23 | Spring clips along the heater housing seam (4 or more) | Hold the two housing shells together | Pushed over the seam |  | No number | two of them 80 mm apart, scanned | none |
| H24 | Lower air duct beside the tunnel | Takes air to the footwell | Push fit |  | No number | not measured | draft |
| H25 | White screw or peg beside the pipes | Unknown | Not visible |  | Unidentified | not measured | none |

## Center console

The console lifts off over the shift lever and handbrake. The gauges, switches, lighter and plugs all mount in it. Where a size says "can be read to about 2 mm", the photos and scans show the part that well, but the figure is not written down here yet.

| Id | Part | What it does | Held by | BMW number | Sure? | Size | Model |
|---|---|---|---|---|---|---|---|
| C01 | Console shell, one piece with both side walls | Carries everything between the seats | 2 screws each side in front, 1 each side at the rear, 1 under the plug behind the handbrake, 2 large screws in the tray |  | No number | 1042 mm long, scanned; about 100 mm deep at the handbrake, estimated; the rear end rises about 45 mm above the tray, scanned | draft, needs redrawing |
| C02 | Cover of the handbrake well, with seams | Trim surface round the handbrake | Glued or wrapped (not visible) |  | No number | can be read to about 2 mm | draft |
| C03 | Stitching of the handbrake well | Seam | Sewn |  | No number | can be read to about 2 mm | draft |
| C04 | Ribs on the inside of the shell (14) | Stiffen the side walls | Molded |  | No number | can be read to about 2 mm | none |
| C05 | Screw bosses inside the rear corners (2) | Take the rear side screws | Molded |  | No number | can be read to about 2 mm | none |
| C06 | Melted rivets that join shell and frame (12) | Hold inner frame pieces to the shell | Melted plastic |  | No number | can be read to about 3 to 5 mm | none |
| C07 | Recessed seats of the front side screws (4) | Seat for the footwell screws | Molded |  | No number | can be read to about 2 mm | draft, needs redrawing |
| C08 | Recessed oval seats of the rear side screws (2) | Seat for the rear side screws | Molded |  | No number | can be read to about 2 mm | none |
| C09 | Molded maker's marks: Allibert Industrie 24222, part box, date clocks | Maker and mold identity | Molded |  | No number | can be read to about 2 mm | none |
| C10 | [Vent grille in front of the chime](../console-vent-cover/) | Lets the chime be heard | Clipped in from outside | 51168398996 | Likely | can be read to about 2 mm | draft, needs redrawing |
| C11 | Green dot sticker on the driver side wall | Factory inspection mark (a guess) | Stuck on |  | No number | can be read to about 3 to 5 mm | none |
| C12 | White crayon marks inside | Factory mark (a guess) | Drawn by hand |  | No number | not measured | none |
| C13 | Grey tape or foam patches inside (3) | Stops rattles (a guess) | Stuck on |  | No number | can be read to about 3 to 5 mm | none |
| C14 | Long tray in the shell | Holds storage insert and cupholder | Molded in one with the shell |  | No number | 61 x 354 mm, scanned | draft, needs redrawing |
| C15 | Large gold screw in the round dish of the tray | Holds console to the tunnel | Turns into the tunnel |  | No number | can be read to about 2 mm | none |
| C16 | Washer under that screw | Spreads the load | Under the screw |  | No number | can be read to about 2 mm | none |
| C17 | Large screw at the strap | Holds the insert or cupholder to the strap | Turns into the clip nut |  | No number | can be read to about 2 mm | none |
| C18 | Steel strap under the tray | Carries the screw of the insert | Hooks round the tray |  | No number | can be read to about 2 mm | none |
| C19 | Clip nut on the strap | Thread for the large screw | Pushed onto the strap |  | No number | can be read to about 2 mm | none |
| C20 | Square tabs with round hole in the tray (2) | Screw points of the storage insert | Molded |  | No number | 64 mm apart, scanned | none |
| C21 | Thin metal spring at the passenger edge of the tray | Holds or earths the insert (a guess) | Clipped on |  | Unidentified | can be read to about 3 to 5 mm | none |
| C22 | Felt pads in the tray (2) | Stops rattles of the insert | Glued |  | No number | can be read to about 2 mm | none |
| C23 | Small hole with boss at the rear of the tray | Screw point of the cupholder | Molded |  | No number | can be read to about 2 mm | none |
| C24 | Storage insert with lid hinge | Storage compartment | Two screws into the tray tabs |  | No number | can be read to about 1 mm | draft |
| C25 | Storage lid | Closes the compartment | Hinge pegs and latch |  | No number | can be read to about 0.5 mm | draft |
| C26 | Loose tray inside the storage insert | Small items | Lies loose |  | No number | can be read to about 2 mm | draft |
| C27 | Cupholder base | Holds two cups | Two screws from above |  | No number | about 150 mm long, 5 mm either way, estimated from the space behind the lid | draft, needs redrawing |
| C28 | Cupholder lid | Cover | Hinge rod |  | No number | about 150 mm long, 5 mm either way, estimated from the space behind the lid | draft, needs redrawing |
| C29 | Cupholder hinge rod | Hinge | Pushed in |  | No number | can be read to about 2 mm | draft |
| C30 | Cupholder springs (2) | Push the lid open | On the rod |  | No number | can be read to about 2 mm | draft |
| C31 | Cupholder screws, not in a photo (2) | Hold the cupholder |  |  | No number | not measured | none |
| C32 | Rear opening in the rising end | Takes the rear insert | Molded |  | No number | 88 mm wide and 54 mm long seen from above, scanned; it slopes, so its true length is greater | draft, needs redrawing |
| C33 | Insert of the rear opening | Small tray | Clips into the notches |  | No number | can be read to about 5 mm | draft |
| C34 | Rear face of the console | Closes the rear |  |  | No number | can be read to about 5 mm | draft, needs redrawing |
| C35 | Dish behind the handbrake | Coin dish | Molded in the shell |  | No number | can be read to about 2 mm | draft, needs redrawing |
| C36 | Rubber plug in the dish, not in a photo | Hides the screw | Pressed in |  | No number | not measured | none |
| C37 | T27 screw under the plug, not in a photo | Holds the rear of the console | Turns into the tunnel bracket |  | No number | not measured | none |
| C38 | Grey bracket on the tunnel behind the rear opening | Probably holds the rear of the console | Two screws |  | Unidentified | can be read to about 3 to 5 mm | none |
| C39 | Screws of that bracket (2) | Hold that bracket to the tunnel |  |  | No number | can be read to about 3 to 5 mm | none |
| C40 | Inner frame: ledge along the trim, driver side | Carries the trim | Rivets and screws |  | No number | can be read to about 2 mm | none |
| C41 | Inner frame: ledge along the trim, passenger side | Carries the trim | Rivets and screws |  | No number | can be read to about 2 mm | none |
| C42 | Frame wall behind the window switches, with three clips | Takes the rear tabs of the trim | Molded |  | No number | can be read to about 1 to 2 mm | none |
| C43 | Screws of the trim at the window switches (2) | Hold the trim to the ledge | Into the trim posts |  | No number | can be read to about 1 to 2 mm | none |
| C44 | Screws of the trim at the switch row (4) | Hold trim and gauge panel |  |  | No number | can be read to about 2 mm | none |
| C45 | [Shifter and window switch trim](../shifter-surround/) | Holds ring, switches, lighter | Screws and rear tabs | 51162491396 | Confirmed | window switch holes 138 to 143 mm apart, center to center, estimated from photos with a ruler | draft |
| C46 | Gauge and radio panel | Holds gauges, heater rings, radio | Side screws, two locating pins on top |  | No number | can be read to about 2 mm | draft, needs redrawing |
| C47 | [Rings of the heater openings](../gauge-ring/) (3) | Trim | Pressed in | 51162491394 | Likely | can be read to about 1 mm | draft |
| C48 | Felt strips on the top edge of the panel (2) | Seal and silence against the dash | Glued |  | No number | can be read to about 2 mm | none |
| C49 | Locating pins at the top corners (2) | Line the console up with the dash | Molded |  | No number | can be read to about 2 mm | none |
| C50 | Holders at the lower edge of the radio opening (2) | Radio cage | Molded |  | No number | can be read to about 2 mm | none |
| C51 | Screws above the radio, not in a photo (2) | Hold the console to the dash | Into the dash |  | No number | not measured | none |
| C52 | Top rail screws of the panel (2) | Hold the top rail to the gauge panel |  |  | No number | can be read to about 3 to 5 mm | none |
| C53 | Long steel bracket, passenger side | Stiffens the console, carries the bolster screws | Screw at the window switch; front end looked loose | 51168410192 | Likely | can be read to about 2 mm | draft, needs redrawing |
| C54 | Long steel bracket, driver side | Stiffens the console, carries the bolster screws | Had fallen out | 51168399499 | Likely | can be read to about 3 mm | draft, needs redrawing |
| C55 | Screw at the rear end of the bracket (2) | Clamps bracket and bolster | Through bracket and shell into the bolster post |  | No number | can be read to about 2 mm | none |
| C56 | [Bolster, driver side: carrier](../console-side-trim/) | Knee pad and trim | Three screws from inside, two tabs | 51162491375 | Likely | can be read to about 2 mm | draft |
| C57 | Bolster, driver side: cover | Trim | Glued, folded over the edge |  | No number | not measured | draft |
| C58 | Bolster, driver side: seam | Seam | Sewn |  | No number | not measured | draft |
| C59 | Bolster, driver side: front and rear posts (2) | Take the screws | Molded |  | No number | can be read to about 3 mm | none |
| C60 | Bolster, driver side: middle post | Takes the screw | Molded |  | No number | not measured | none |
| C61 | Bolster, driver side: locating tabs (2) | Line it up | Molded |  | No number | can be read to about 3 to 5 mm | none |
| C62 | Oval sticker inside the bolster | Production mark | Stuck on |  | No number | can be read to about 3 to 5 mm | none |
| C63 | [Bolster, passenger side: complete](../console-side-trim/) | Knee pad and trim | Three screws from inside, two tabs | 51162491376 | Likely | can be read to about 2 to 3 mm | draft |
| C64 | Bolster screws, not in a photo (6) | Hold both bolsters | From inside the console |  | No number | not measured | none |
| C65 | Recesses for the bolster posts (6) | Seat for the posts | Molded |  | No number | can be read to about 2 mm | none |
| C66 | Slots for the bolster tabs (4) | Take the tabs | Molded |  | No number | can be read to about 2 mm | none |
| C67 | Black block at the rear end of the bolster seat (2) | Fills the gap (a guess) | Glued (a guess) |  | No number | can be read to about 3 to 5 mm | none |
| C68 | Clock: case | Houses the movement | Held by the carrier bar | 62132491474 | Confirmed | can be read to about 2 mm | draft, needs redrawing |
| C69 | Clock: face, hands and glass | Reads time |  | part of 62132491474 | Likely | can be read to about 1 mm | draft |
| C70 | Clock: chrome ring | Trim | Pressed on | part of 62132491474 | Likely | can be read to about 1 mm | draft |
| C71 | Clock: lamp holder with lamp | Lights the face | Quarter turn | 62132695217 with bulb 62132695218 | Likely | can be read to about 3 to 5 mm | none |
| C72 | Clock: blade contacts and studs (2) | Power and signal | Molded in |  | No number | can be read to about 3 to 5 mm | none |
| C73 | Clock: plug with about 10 cm of wires | Connects the gauge | Pushed on | part of gauge harness 61102496317 | Likely | can be read to about 3 to 5 mm | none |
| C74 | Voltmeter: case | Houses the movement | Held by the carrier bar | 62132695215 | Confirmed | can be read to about 2 mm | draft, needs redrawing |
| C75 | Voltmeter: face, hands and glass | Reads battery voltage |  | part of 62132695215 | Likely | can be read to about 1 mm | draft |
| C76 | Voltmeter: chrome ring | Trim | Pressed on | part of 62132695215 | Likely | can be read to about 1 mm | draft |
| C77 | Voltmeter: lamp holder with lamp | Lights the face | Quarter turn | 62132695217 with bulb 62132695218 | Likely | can be read to about 3 to 5 mm | none |
| C78 | Voltmeter: blade contacts and studs (3) | Power and signal | Molded in |  | No number | can be read to about 3 to 5 mm | none |
| C79 | Voltmeter: plug with about 10 cm of wires | Connects the gauge | Pushed on | part of gauge harness 61102496317 | Likely | can be read to about 3 to 5 mm | none |
| C80 | Oil temperature gauge: case | Houses the movement | Held by the carrier bar | 62132497680 | Confirmed | can be read to about 2 mm | draft, needs redrawing |
| C81 | Oil temperature gauge: face, hands and glass | Reads oil temperature |  | part of 62132497680 | Likely | can be read to about 1 mm | draft |
| C82 | Oil temperature gauge: chrome ring | Trim | Pressed on | part of 62132497680 | Likely | can be read to about 1 mm | draft |
| C83 | Oil temperature gauge: lamp holder with lamp | Lights the face | Quarter turn | 62132695217 with bulb 62132695218 | Likely | can be read to about 3 to 5 mm | none |
| C84 | Oil temperature gauge: blade contacts and studs (3) | Power and signal | Molded in |  | No number | can be read to about 3 to 5 mm | none |
| C85 | Oil temperature gauge: plug with about 10 cm of wires | Connects the gauge | Pushed on | part of gauge harness 61102496317 | Likely | can be read to about 3 to 5 mm | none |
| C86 | Carrier bar across the gauges | Clamps all three gauges | Screws |  | No number | can be read to about 2 mm | none |
| C87 | Screws of the carrier bar (4) | Hold the bar | Into the panel |  | No number | can be read to about 3 to 5 mm | none |
| C88 | Lighter socket | Power for lighter or plug | Held by its sleeve | 61346973036 | Confirmed | can be read to about 3 to 5 mm | none |
| C89 | Lit ring of the lighter | Lights the opening | Clipped in |  | No number | can be read to about 2 mm | none |
| C90 | Lamp pipe and holder of the lighter | Lights the ring | Clipped to the socket |  | No number | can be read to about 3 to 5 mm | none |
| C91 | Plug of the lighter, red and white wire | Power | Pushed on |  | No number | can be read to about 3 to 5 mm | none |
| C92 | Plug of the lighter, brown wire | Ground | Pushed on |  | No number | can be read to about 3 to 5 mm | none |
| C93 | Small lamp on a lead beside it | Lighting (a guess) | Loose |  | Unidentified | can be read to about 3 to 5 mm | none |
| C94 | Lighter element, not in a photo | Cigarette lighter |  | 61348372912 | Likely | not measured | none |
| C95 | Seat heater switch, left | Switches seat heater | Snaps into the trim from above | 61311387917 or 61312491477 | Confirmed | can be read to about 2 mm | draft |
| C96 | Plug of the seat heater switch, left | Connects the switch | Snaps on; latch |  | No number | can be read to about 3 to 5 mm | none |
| C97 | A/C and recirculation switch (double) | Switches the A/C and recirculation | Snaps into the trim from above | 61312491478 | Confirmed | can be read to about 2 mm | draft |
| C98 | Plug of the A/C and recirculation switch (double) | Connects the switch | Snaps on; latch |  | No number | can be read to about 3 to 5 mm | none |
| C99 | Rear defrost switch | Switches rear defrost | Snaps into the trim from above | 61318381912 | Confirmed | can be read to about 2 mm | draft |
| C100 | Plug of the rear defrost switch | Connects the switch | Snaps on; latch |  | No number | can be read to about 3 to 5 mm | none |
| C101 | ASC switch | Switches the traction control off and on | Snaps into the trim from above | 61318381971 | Confirmed | can be read to about 2 mm | draft |
| C102 | Plug of the ASC switch | Connects the switch | Snaps on; latch |  | No number | can be read to about 3 to 5 mm | none |
| C103 | Seat heater switch, right | Switches seat heater | Snaps into the trim from above | 61311387917 or 61312491477 | Confirmed | can be read to about 2 mm | draft |
| C104 | Plug of the seat heater switch, right | Connects the switch | Snaps on; latch |  | No number | can be read to about 3 to 5 mm | none |
| C105 | Hazard switch | Hazard lights | Snaps into the shell | 61311374220 | Confirmed | 57 x 25 mm, scanned | draft, needs redrawing |
| C106 | Plug of the hazard switch | Connects the switch | Snaps on |  | No number | can be read to about 3 to 5 mm | none |
| C107 | Window switch, driver side | Driver window | Snaps into the trim | 61318368941 | Confirmed | can be read to about 0.5 mm | draft |
| C108 | Window switch, passenger side | Passenger window | Snaps into the trim | 61318368941 | Confirmed | can be read to about 0.5 mm | draft |
| C109 | Plug of a window switch (2) | Connects the switch | Snaps on |  | No number | can be read to about 3 to 5 mm | none |
| C110 | Loose blue plug | Not settled |  |  | Unidentified | can be read to about 3 to 5 mm | none |
| C111 | Loose purple plug | Not settled |  |  | Unidentified | can be read to about 3 to 5 mm | none |
| C112 | Chime: barrel with flange | Warning chime. Sounds for belts, lights and key | Snaps into the driver side wall | 65818360995 | Likely | can be read to about 2 mm | none |
| C113 | Chime: green back with contacts | Contacts | Snaps into the barrel | part of 65818360995 | Likely | can be read to about 3 to 5 mm | none |
| C114 | Plug of the chime, three wires | Connects it | Pushed on |  | No number | can be read to about 3 to 5 mm | none |
| C115 | Diagnostic socket, 16 pins | Lets a reader talk to the car's computers | In its holder |  | No number | not measured | draft |
| C116 | [Holder plate of the socket](../diagnostic-socket-bracket/) | Holds the socket | Two screws (one seen) | 61107832041 | Likely | can be read to about 3 to 5 mm | none |
| C117 | Screw of the holder plate (2) | Hold the plate |  |  | No number | can be read to about 3 to 5 mm | none |
| C118 | [Cover of the diagnostic socket, marked OBD](../phone-connection-cover/) | Closes the opening | Hooks and catches | 51162497214 | Likely | can be read to about 1.5 mm | draft |
| C119 | Strap of the cover | Keeps the cover on the car |  |  | No number | can be read to about 3 to 5 mm | draft |
| C120 | Small metal clip that holds the strap | Anchor of the strap |  |  | No number | can be read to about 3 to 5 mm | none |
| C121 | Zip tie on the cover | Holds the cover since the strap broke |  |  | No number | not measured | none |
| C123 | Opening in the shell, edge melted inside | Opening for the diagnostic socket |  |  | No number | can be read to about 2 mm | draft, needs redrawing |
| C124 | Handbrake lever: tube and ratchet | Parking brake | Bolted to the tunnel |  | No number | can be read to about 3 mm | draft |
| C125 | Handbrake grip | Grip | Pushed on | 34412227557 | Likely | can be read to about 3 to 5 mm | draft |
| C126 | Release button | Releases the ratchet |  | 34411152393 | Likely | can be read to about 3 to 5 mm | draft |
| C127 | Handbrake boot | Closes the slot | Frame clips into the slot | 34408407619 | Likely | can be read to about 5 mm | draft |
| C128 | Frame of the handbrake boot | Holds the boot | Four clips and a rear tongue |  | No number | the slot it fits is about 53 x 288 mm, scanned | none |
| C129 | Clips round the handbrake slot (4) | Hold the boot frame | Molded |  | No number | can be read to about 2 mm | none |
| C130 | Base of the handbrake | Carries the lever | Bolts | 34411158013 | Likely | can be read to about 5 mm | draft, needs redrawing |
| C131 | Cable ends with threads (2) | Pull the rear brakes |  |  | No number | can be read to about 3 mm | draft, needs redrawing |
| C132 | Adjusting nuts (2) | Set the cables | On the cable ends | 34411151209 or 34411151208 | Likely | can be read to about 2 mm | draft |
| C133 | Switch of the handbrake light | Brake warning light | Screw (a guess) |  | No number | can be read to about 3 to 5 mm | none |
| C134 | Wire of that switch | Carries the signal of the handbrake switch |  |  | No number | can be read to about 3 to 5 mm | none |
| C135 | Chrome shifter ring | Holds the boot | Twelve screws |  | No number | can be read to about 1 mm | draft |
| C136 | Screws of the ring (12) | Hold the ring and boot | Into the trim |  | No number | can be read to about 1 mm | draft |
| C137 | Spring clips under the ring (7) | Hold the original boot frame | Pushed on |  | No number | can be read to about 3 to 5 mm | none |
| C138 | Leather shifter boot | Closes the opening | Under the ring | 25112491449 | Likely | can be read to about 5 mm | draft |
| C139 | Shift lever | Changes gear |  | 25117527254 | Likely | can be read to about 2 mm | draft |
| C140 | Rubber dust boot of the lever | Keeps out noise and water | Over the tunnel edge | 25111221700 | Likely | can be read to about 2 to 3 mm | draft |
| C141 | Insulation under the leather boot, not in a photo | Keeps out noise |  |  | No number | not measured | none |
| C144 | Bracket for the tray screw on the tunnel | Takes the large gold screw | Welded (a guess) |  | No number | can be read to about 5 mm | none |
| C145 | Front side screws (4) | Hold the console in the footwells | Into the dash frame |  | No number | not measured | none |
| C146 | Rear side screws (2) | Hold the rear of the console | Through the shell sides |  | No number | not measured | none |
| C147 | Loose screws lying round the shift lever (2) | Unknown. Came from somewhere on the console |  |  | Unidentified | not measured | none |

## Insulation, carpet and foam

| Id | Part | What it does | Held by | BMW number | Sure? | Size | Model |
|---|---|---|---|---|---|---|---|
| N01 | Firewall insulation | Blocks engine noise and heat | Push buttons N03 | 51488397980 or 51488397680 | Likely | not measured | none |
| N02 | Tunnel insulation | Blocks noise and heat of the gearbox | Push buttons | 51488397981 | Likely | not measured | none |
| N03 | [Round buttons in the insulation](../insulation-button/) (2 or more) | Pin the insulation to the body | Push fit over a stud or into a hole | 51481915964 or 61131373669 | Likely | 7.5 mm hole for the first, catalog | none |
| N04 | Floor carpet | Covers the floor and tunnel | Hooks, clips and trim edges | 51478399861 till 4/1999 | Likely | not measured | draft |
| N05 | Tunnel carpet | Covers the tunnel | Glue and console pressure | part of the carpet set | Likely | not measured | draft |
| N06 | Black foam pads on the supports (2) | Stop rattles between the support and the control units | Glued |  | No number | lower one about 35 x 24 mm, scanned | none |
| N07 | Foam strip on the dash edge | Stops rattles against the glove box frame | Glued |  | No number | not measured | none |
| N08 | Cloth tape on the harnesses (many) | Bundles wires and stops noise | Wrapped |  | No number | not measured | none |
| N09 | Foam strip along the right body bracket | Stops rattles | Glued |  | No number | not measured | none |
| N10 | Bent brown strip beside the right support | Unknown | Not visible |  | Unidentified | not measured | none |

## Trim round the opening

| Id | Part | What it does | Held by | BMW number | Sure? | Size | Model |
|---|---|---|---|---|---|---|---|
| T01 | [Passenger kick panel with loudspeaker grille](../kick-panel/) | Covers the side wall and the loudspeaker | Buttons T02 and panel locks T03 | 51438399854 | Confirmed | grille about 78 x 114 mm, scanned | draft |
| T02 | [Button of the kick panel](../kick-panel-button/) (1 seen) | Holds the panel to the wall | Push and lock | 51458116321 | Likely | not measured | draft |
| T03 | Leather-look trim on the dash end beside the console | Joins the dash to the console | Screws |  | No number | not measured | draft |
| T04 | Passenger dash cover | Upper and front face of the dash | Screws and clips | 51458399940 | Likely | not measured | draft |
| T05 | [Driver dash cover and instrument hood](../instrument-panel-surround/) | Surrounds the instruments | Screws | 51458399919 | Likely | not measured | draft |
| T06 | Glove box frame screw points (4 seen) | Hold the glove box | Screws |  | No number | not measured | draft |
| T07 | Headliner or roof edge trim | Covers the roof edge | Clips |  | No number | not measured | none |
| T08 | Driver door panel with armrest and handle | Inner face of the door | Clips and screws |  | No number | not measured | draft |

## Driver controls in view

| Id | Part | What it does | Held by | BMW number | Sure? | Size | Model |
|---|---|---|---|---|---|---|---|
| P01 | Steering wheel with airbag | Steering | Center bolt |  | No number | not measured | draft |
| P02 | Wiper stalk | Works the wipers and washers | Clips into the switch carrier | 61318360919 | Likely | not measured | draft |
| P03 | Cruise control stalk | Sets the cruise speed | Clips or screws to the column | 61318360926 | Likely | not measured | draft |
| P04 | Instrument cluster | Speed, revs, fuel and temperature | 2 screws ST4.2 x 13 | 62112497691, replaced by 62112497693 | Likely | screws catalog | draft |
| P05 | Accelerator pedal | Works the throttle | Floor hinge | 35411158855 | Likely | not measured | draft |

## Passenger door edge

Hinges and door check are safety parts. Display models only.

| Id | Part | What it does | Held by | BMW number | Sure? | Size | Model |
|---|---|---|---|---|---|---|---|
| D01 | Passenger door check | Stops the door and holds it open | Pin to the body, 2 M6 bolts to the door | 51218397708 | Confirmed | M6 bolts catalog | draft |
| D02 | Upper door hinge, passenger side | Carries the door | Bolts and M8 nuts | 41521960234 | Likely | M8 nuts catalog | draft |
| D03 | Lower door hinge, passenger side | Carries the door | Bolts and M8 nuts | 41511960206 | Likely | M8 nuts catalog | draft |
| D04 | Rubber boot of the door harness | Guards the wires between door and body | Pushed into holes at both ends | part of 61108380831 | Likely | not measured | draft |

## Wiring and loose plugs

| Id | Part | What it does | Held by | BMW number | Sure? | Size | Model |
|---|---|---|---|---|---|---|---|
| W01 | Main wiring harness | Joins nearly everything electric in the cabin | Ties, clips and plugs | 61108384035 for 9/1998 to 4/1999, 61108383840 before | Likely | not measured | none |
| W02 | Grey cable sleeve with a tie behind the left support | Guards wires or a coax cable | Tie |  | Unidentified | not measured | none |
| W03 | Taped lead with a cream-colored end, tied to the cross tube | Unknown. Possibly the glove box light, which is off with the glove box | Loose |  | Unidentified | not measured | none |
| W04 | Second cable tie on the cross tube | Holds the lead of W03 | Ratchet tie | 61131377134 or 61138377065 | Likely | 4.8 mm wide catalog | none |
| W05 | Black multi-pin plugs of the radio area (3 or more) | Radio power, speakers and antenna feed | Latches |  | No number | not measured | none |
| W06 | White, grey and red small plugs behind the console (5 or more) | Gauges, lighter, switches and lamps | Latches |  | No number | not measured | none |
| W07 | Dash harness down the left side of the heater | Feeds the radio, heater and console | Tape and ties | part of W01 | Likely | not measured | none |

## Parts of the body

These are welded to the car and painted with it, so they have no part number of their own in the list used here.

| Id | Part | What it does | Held by | BMW number | Sure? | Size | Model |
|---|---|---|---|---|---|---|---|
| B01 | Yellow body bracket right of the glove box | Carries the outer support and the control unit holder | Welded to the body |  | No number | about 95 mm long and 70 mm deep, scanned | none |
| B02 | Rusty bolt or clip on a small orange-brown tab | Unknown. Possibly an earth point or a dash end fixing | Threads |  | Unidentified | not measured | none |
| B03 | Yellow-green bracket with a captive clip tab under the control units | Front rest of the control units. The square hole takes a trim clip | Welded |  | No number | not measured | none |
| B04 | Large gold body bolt with lettering on its head | Unknown. Holds a body bracket under the driver side of the dash | Threads |  | Unidentified | not measured | none |
| B05 | Transmission tunnel and floor, yellow | Tunnel under the console | Welded |  | No number | not measured | none |
| B06 | Tunnel opening round the shift lever, seal lip | Lets the shift lever through | Boot pushes over the edge |  | No number | not measured | none |
| B07 | Yellow shelf under the control units | Carries the control units | Welded to the firewall |  | No number | not measured | none |
| B08 | Yellow plate under the airbag control unit | Seat for the airbag control unit | Welded to the tunnel |  | No number | about 160 x 135 mm, scanned | none |

## Added later, not factory

None of this left the factory with the car. Leave it out of a stock rebuild.

| Id | Part | What it does | Held by | BMW number | Sure? | Size | Model |
|---|---|---|---|---|---|---|---|
| A01 | OBDLink CX diagnostic reader | Sends the car's fault codes to a phone | Plugs into the 16-pin diagnostic socket |  | Confirmed | not measured | none |
| A02 | Dark red tap connectors on the factory wires (3 or more) | Tap a factory wire without cutting it | Snap closed round the wire |  | No number | not measured | none |
| A03 | Clear insulated blade terminals (3 or more) | Plug into the taps A02 | Push fit |  | No number | not measured | none |
| A04 | Pink crimp butt splices (2 or more) | Join two wires | Crimped |  | No number | not measured | none |
| A05 | Green, brown, blue and yellow-green add-on wires (4 or more) | Unknown. They tap the body computer, so an alarm, remote or window module is likely | Run loose under the dash into a black sleeve at the tunnel |  | Unidentified | not measured | none |
| A06 | Black sleeve at the tunnel foot | Bundles A05 | Loose |  | Unidentified | not measured | none |
| A07 | Radio, grey metal case | Plays music | Metal cage A08 |  | No number | not measured | draft |
| A08 | Mounting cage of the radio | Holds the radio in the opening | Bent tabs |  | Likely | not measured | none |
| A09 | Radio adapter harness | Joins the radio to the car's plug | Lever splices A10 |  | No number | not measured | none |
| A10 | Clear lever splices with orange levers (8 or more) | Join wires without solder | Lever clamps each wire |  | No number | not measured | none |
| A11 | Labelled blue radio leads (2) | P.CONT switches an amplifier or antenna on; the other is for a steering wheel remote | Loose or spliced |  | Confirmed | not measured | none |
| A12 | Antenna and coax cables (2 or more) | Radio or microphone signals | Plug at the radio |  | Unidentified | not measured | none |
| A13 | Small black module in a clip-on holder | Unknown. Yellow, orange and brown wires go in at the top | Sits in a black holder with one screw hole |  | Unidentified | not measured | none |
| A14 | Black boxes and grey panel in the passenger footwell (2 or 3) | Unknown. The long black grained one may be the glove box, which is off the car, and the grey metal one the radio | Loose |  | Unidentified | not measured | none |
| A15 | Ring terminal on a black lead | Earth connection | Screw through the ring |  | Likely | not measured | none |

## Still open

**A close, sharp photo would settle these:**

- S11: Ribbed grey-white strut behind the control unit harness
- S16: Second brown bracket with a socket-head bolt, upper right
- S19: Cross plate with a long pressed ridge, driver side
- S21: White steel angle pieces above the cross tube
- S22: Small steel tab under the dash edge
- H07: Clear film or cup over the lower housing
- H22: Round mesh grille beside the housing
- H25: White screw or peg beside the pipes
- N10: Bent brown strip beside the right support
- W02: Grey cable sleeve with a tie behind the left support
- B02: Rusty bolt or clip on a small orange-brown tab
- B04: Large gold body bolt with lettering on its head
- A13: Small black module in a clip-on holder

**Only the owner of the car can say what these are:**

- A05: Green, brown, blue and yellow-green add-on wires
- A06: Black sleeve at the tunnel foot
- A12: Antenna and coax cables
- A14: Black boxes and grey panel in the passenger footwell
- A15: Ring terminal on a black lead

