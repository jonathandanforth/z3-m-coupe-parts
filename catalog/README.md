# Printable parts catalog

Non-metal parts of the 1999 BMW M Coupe (US, S52) that could reasonably be 3D printed.

242 OEM parts and 3 alternatives, covering 570 BMW part numbers. Each part has its own folder with a brief: numbers, sizes to measure, install order and print notes. [parts.csv](parts.csv) has one row per BMW number, for sorting and filtering.

- **Good:** small or simple enough to print as it is.
- **Possible:** probably longer than the 256 mm bed, or a visible surface that needs finishing.
- Suitability is a judgment made before measuring.
- Almost no sizes are published for these parts. Anything unmeasured is a checklist in the part's folder, never a guess.
- Models other people have published are in [existing-models.md](existing-models.md). Look there before starting a part.
- Parts left out, with the reason, are in [not-for-printing.md](not-for-printing.md).
- Parts identified from photos of a loose lot, including roadster and non-printable ones, are in [photographed-parts.md](photographed-parts.md).
- Trunk sizes, and how the car being measured differs from stock, are in [reference-car.md](reference-car.md).
- The parts lists of all 317 BMW diagram pages for the car were read. [coverage.md](coverage.md) lists them with links.

## OEM parts with alternatives

| OEM part | OEM copy | Alternative | Alternative status |
|---|---|---|---|
| Air box, 13711406502 | [v0.1.0, not a drop-in yet](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/oem-airbox/oem-airbox) | [Growl air box](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/growl-airbox/growl-airbox), custom and louder | v0.4.0, not printed, paused |
| Three-piece ducktail, 82110004278 | [draft, not measured](../ducktail-spoiler/) | Same spoiler with a rear wiper cutout | draft, not measured |
| Window switch sleeves in the shifter surround, 51162491396 | [draft, not measured](../shifter-surround/) | [Window switch brace](../window-switch-brace/), a glued repair | draft, not measured |
| Antenna rod, 65218375160 | none, electrical part | [Antenna hole plug](../antenna-plug/), custom | printed in yellow PLA, on the car |
| Original speaker mounts | none, the speakers are electrical | [Speaker adapter](../speaker-adapter/), custom, for 5.25 and 6.5 inch speakers | made in Tinkercad, worked |

To add one, give the alternative its own folder, link it from the OEM part's Models table, and add a row here.

## Install order, trunk and pillars

The trims overlap, so they go in from the back forward and from the bottom up:

1. [rear trunk side trim (wheel housing)](../rear-trunk-side-trim/)
2. [C-pillar trim](../c-pillar-trim/) and [B-pillar trim, lower](../b-pillar-trim-lower/)
3. [inner sill strip](../sill-inner-strip/) and [front luggage railing (upper side trim)](../front-luggage-railing/)
4. [B-pillar trim, upper](../b-pillar-trim-upper/), which goes over the front edge of the railing
5. [rear luggage railing (upper side trim)](../rear-luggage-railing/)
6. [roller blind support](../roller-blind-support/)

This is the reverse of the removal order in the [BMW repair instructions](https://workshop-manuals.com/bmw/3_series_e36/m_coupe_s52_coupe/2_repair_instructions/51__body_equipment_(coupe)/). BMW's names there differ from the parts diagrams, so which name means which panel is inferred. Confirm it at the car.

## Parts

### Pillars

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [A-pillar trim](../a-pillar-trim/) | 51438400147, 51438400148 | 1 per side | Possible | Not started |
| [B-pillar trim, upper](../b-pillar-trim-upper/) | 51438400149, 51438400150 | 1 per side | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [B-pillar trim, lower](../b-pillar-trim-lower/) | 51438400117, 51438400118 +2 more | 1 per side | Possible | Not started |
| [C-pillar trim](../c-pillar-trim/) | 51438400151, 51138400152 | 1 per side | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Seat belt guide cover](../pillar-trim-cover/) | 51438401889 | 2 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |

### Trunk sides

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Front luggage railing (upper side trim)](../front-luggage-railing/) | 51478400111, 51478400112 +2 more | 1 per side | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Rear luggage railing (upper side trim)](../rear-luggage-railing/) | 51478400113, 51478400114 +2 more | 1 per side | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Front luggage side panel](../front-luggage-side-panel/) | 51478400119, 51478401668 +3 more | 1 per side | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Rear trunk side trim (wheel housing)](../rear-trunk-side-trim/) | 51478399997, 51478401834 +2 more | 1 per side | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Roller blind support](../roller-blind-support/) | 51478400115, 51478400116 +2 more | 1 per side | Good | Draft shape in [cargo cover holder](../cargo-cover-holder/), not measured |
| [Lashing eye cap](../lashing-eye-cap/) | 51478149010, 51478400799 | 3 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Trunk side trim support](../trunk-side-support/) | 51478400375, 51478400376 | 1 per side | Good | Not started |
| [Trunk panel locking button](../trunk-locking-button/) | 51468401895, 51468400411 | 6 | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [Water channel cover, side](../trunk-water-channel-cover/) | 51498407089, 51498407090 | 1 per side | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Luggage cover clamp](../roller-blind-clamp/) | 51478410040 | 4 | Good | Draft shape in [trim parts](../trim-parts/), not measured |

### Trunk rear and floor

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Tail trim panel](../tail-trim-panel/) | 51478411412, 51478411413 | 1 | Possible | Not started |
| [Loading sill cover](../loading-sill-cover/) | 51478401896, 51478401897 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Loading sill screw cap](../loading-sill-cap/) | 51478401899, 51478401898 | 4 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Water channel cover, rear](../trunk-water-channel-cover-rear/) | 51498401011, 51498401012 | 1 per side | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [M Mobility kit holder](../mobility-kit-holder/) | 51478411058, 51478411134 | 1 each | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [Tool tray](../tool-tray/) | 71111096022 | 1 | Possible | Draft, not measured |
| [Jack tray](../jack-tray/) | 71111096023 | 1 | Possible | Draft shape in [trim parts](../trim-parts/), not measured |
| [Battery cover](../battery-cover/) | 51712268654 | 1 | Possible | Not started |
| [Battery box](../battery-box/) | 51712268653 | 1 | Possible | Not started |
| [Battery spacer block](../battery-spacer/) | 51712268655 | 1 | Good | Not started |
| [Spare bulb box](../spare-bulb-box/) | 63212318127 | 1 | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [M Mobility System holder](../mobility-system-holder/) | 51477894325 | 1 | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [Cabin air outlet](../cabin-air-outlet/) | 64228390234 | 1 | Possible | Draft, not measured |

### Tailgate

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Tailgate window trim, side](../tailgate-side-trim/) | 51498400141, 51498400142 | 1 per side | Possible | Not started |
| [Tailgate window trim, upper](../tailgate-upper-trim/) | 51498400143 | 1 | Possible | Not started |
| [Tailgate lower trim panel](../tailgate-lower-panel/) | 51498400140, 51498407095 | 1 | Possible | Not started |
| [Tailgate railing](../tailgate-railing/) | 51498400144, 51498401702 | 1 | Possible | Not started |
| [Tailgate trim insert](../tailgate-insert/) | 51498407096, 51498407097 | 1 | Good | Not started |
| [Tailgate pull grip](../tailgate-grip/) | 51498407098, 51498407099 | 1 | Good | Not started |
| [Tailgate lock trim](../tailgate-lock-trim/) | 51498407622, 51498407623 | 1 | Good | Not started |
| [Tailgate hinge cover](../tailgate-hinge-cover/) | 51718401013, 51718401014 | 1 per side | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Tailgate outer grip](../tailgate-handle/) | 51228400128 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Rear license plate base](../rear-plate-base/) | 51138411032 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Rear spoiler](../rear-spoiler/) | 51718401850 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Ducktail spoiler, three-piece](../ducktail-spoiler/) | 82110004278 | 1 kit | Possible | Draft, not measured |
| [Tailgate rod clip](../tailgate-securing-clip/) | 51247065559 | 2 | Good | Not started |

### Luggage cover and storage boxes

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Luggage cover end cover](../roller-blind-end-cover/) | 51478400135, 51478400136 +2 more | 1 per side | Good | Draft shape in [cargo cover case](../cargo-cover-case/), not measured |
| [Luggage net hook](../roller-blind-hook/) | 51448400407, 51448400408 | 1 per side | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [Roller blind spacer](../roller-blind-spacer/) | 11742241414 | 4 | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [Rear storage box](../rear-storage-box/) | 51468400131, 51468401474 +12 more | 1 | Possible | Draft shape in [trim parts](../trim-parts/), not measured |
| [Storage box cover](../stowage-box-lid/) | 51468400412, 51468400413 +5 more | 1 | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [Storage box cap](../stowage-box-cap/) | 51468401861, 51468401481 +5 more | 4 | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [Partition side panel](../partition-side-panel/) | 51468400129, 51468400130 +12 more | 1 per side | Possible | Draft shape in [trim parts](../trim-parts/), not measured |
| [Partition speaker cover](../partition-speaker-cover/) | 51468400235 | 1 | Possible | Draft shape in [trim parts](../trim-parts/), not measured |
| [CD changer and amplifier trim](../cd-changer-trim/) | 51478407140, 51478407190 | 1 | Possible | Draft shape in [trim parts](../trim-parts/), not measured |
| [Hi-fi trim cover](../hifi-trim-cover/) | 51478407258, 51478407542 | 1 | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [Subwoofer trim panel](../subwoofer-trim/) | 51468400391, 51468400392 | 1 | Possible | Draft shape in [trim parts](../trim-parts/), not measured |

### Dashboard and vents

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Dash lower trim, driver side](../dash-lower-trim-left/) | 51458399807, 51458399809 | 1 | Possible | Not started |
| [Dash lower trim, passenger side](../dash-lower-trim-right/) | 51458397454 | 1 | Possible | Not started |
| [Pedal area trim](../foot-control-trim/) | 51458397591 | 1 | Possible | Not started |
| [Dash screw cap](../dash-screw-cap/) | 51458399931, 51458399932 +5 more | 3 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Fog lamp switch cover](../fog-lamp-switch-cover/) | 51458397824, 51458400290 | 1 | Good | Not started |
| [Headlight aim control cover](../headlight-aim-cover/) | 51458397823, 51458400289 | 1 | Good | Not started |
| [Switch covering, left](../switch-cover-left/) | 51458398844 | 1 | Good | Not started |
| [Dash cover](../dash-small-cover/) | 51168104346 | 1 | Good | Not started |
| [Defroster nozzle cover](../defroster-cover/) | 64228399935, 64228399936 +2 more | 1 per side | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Center air vent](../center-vent/) | 64228397713, 64222491576 +4 more | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Side air vent](../side-vent/) | 64228397715, 64228397716 | 1 per side | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Glove box](../glove-box/) | 51458399610, 51458399612 | 1 | Possible | Not started |
| [Glove box hinge pin](../glove-box-pin/) | 51458397589 | 2 | Good | Not started |
| [Glove box catch](../glove-box-catch/) | 51458397597, 51161849472 +2 more | 1 set | Good | Not started |
| [Glove box cover](../glove-box-cover/) | 51168410477 | 1 | Good | Not started |
| [Kick panel](../kick-panel/) | 51438399853, 51438399854 +2 more | 1 per side | Possible | Not started |
| [Heater control panel](../heater-control-panel/) | 64118398898, 64118398937 | 1 each | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Heater control knob and ring](../heater-control-knob/) | 64118398837, 64118380216 +1 more | to be confirmed | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Instrument panel surround](../instrument-panel-surround/) | 51458399919, 51458399607 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Panel turn lock and insert](../panel-turn-lock/) | 51161932255, 51711916199 +1 more | 2 of each | Good | Not started |
| [Kick panel button](../kick-panel-button/) | 51458116321, 51438399616 | 2 | Good | Not started |
| [Single switch frame](../switch-frame/) | 61311387996 | 1 | Good | Not started |
| [Light switch knob and cover](../light-switch-knob/) | 61318389547, 61318389880 +5 more | 1 of each | Good | Not started |
| [Mirror switch knob](../mirror-switch-knob/) | 61311372463 | 1 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Side air duct](../side-window-defrost-duct/) | 64228410705, 64228410706 | 1 per side | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Dash air duct set](../dash-air-ducts/) | 51458398109 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Evaporator cover](../evaporator-cover/) | 64111376851 | 1 | Possible | Not started |
| [Heater blower housing](../blower-housing/) | 64111370934 | 1 | Possible | Not started |
| [Heater control lever](../heater-control-lever/) | none found | to be confirmed | Good | Draft 1, sizes estimated |

### Center console

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Console lid](../console-lid/) | not confirmed | 1 | Good | Model v0.8.0 (satin), not printed; v0.5.0 printed and in use |
| [Cup holder](../cup-holder/) | 51168398250, 51168413622 +1 more | 1 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Phone connection cover](../phone-connection-cover/) | 51162497214, 51168412639 | 1 | Good | Not started |
| [Rear switch panel](../rear-switch-cover/) | 51168407211 | 1 | Good | Not started |
| [Front console tray](../console-tray-front/) | 51168119624 | 1 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Rear console tray](../console-tray-rear/) | 51168399088 | 1 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Console tray frame](../console-tray-frame/) | 51168399321, 51168398836 +1 more | 1 each | Good | Not started |
| [Console switch blank, small](../console-plug/) | 51168400712 | 1 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Shifter surround](../shifter-surround/) | 51162491396, 51168411423 +5 more | 1 | Good | Draft, not measured |
| [Shifter covering insert](../shifter-insert/) | 25112491560 | 1 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Console switch blank, large](../console-cover/) | 51162492136 | 1 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Console side grille](../console-vent-cover/) | 51168398996, 51168398997 | 1 | Good | Not started |
| [Console rear cover](../console-rear-cover/) | 51168399268, 51168399269 | 1 | Good | Not started |
| [Console side trim](../console-side-trim/) | 51162491375, 51162491376 +4 more | 1 per side | Possible | Not started |
| [Center gauge and radio panel](../center-gauge-panel/) | 51162491388, 51162491389 +5 more | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Gauge and shifter trim rings](../gauge-ring/) | 51162491394, 51162491402 | to be confirmed | Good | Draft shape in the [car model](../m-coupe-master/), not measured |

### Doors, sills and roof

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Door window channel cover](../door-window-channel-cover/) | 51418397817, 51418397818 | 1 per side | Possible | Not started |
| [Door speaker cover](../door-speaker-cover/) | 51418397539, 51418397540 | 1 per side | Good | Draft, not measured |
| [Door coin box](../door-coin-box/) | 51418397813 | 1 | Good | Not started |
| [Door molding](../door-molding/) | 51418398737, 51418398738 +4 more | 1 per side | Possible | Not started |
| [Door covering](../door-covering/) | 51418407767, 51418407768 | 1 per side | Good | Draft shape in the [interior](../interior/), measured from photos |
| [Door screw cover](../door-screw-cover/) | 51411903734, 51418398921 | to be confirmed | Good | Not started |
| [Door trim bush](../door-bush/) | 51418144139 | 2 | Good | Not started |
| [Inner sill strip](../sill-inner-strip/) | 51478399867, 51478399868 | 2 | Possible | Draft, not measured |
| [Outer sill cover](../sill-outer-cover/) | 51472493807, 51472493808 +2 more | 1 per side | Possible | Not started |
| [Headliner strip](../headliner-strip/) | 51448407654 | 1 | Possible | Not started |
| [Headliner rear corner cover](../headliner-rear-cover/) | 51448400153, 51448400154 | 1 per side | Possible | Not started |
| [Grab handle cover](../grab-handle-cover/) | 51448407626, 51162699051 | 2 each | Good | Not started |
| [Rear speaker cover](../rear-speaker-cover/) | 51442267171, 51442253889 | 2 | Good | Not started |
| [Sun visor bracket](../sun-visor-bracket/) | 51168243576 | 2 | Good | Not started |
| [Interior mirror base cover](../mirror-base-cover/) | 51161954117 | 1 | Good | Not started |
| [Outer door handle cover](../door-handle-cover-outer/) | 51218400195, 51218400196 +2 more | 1 per side | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Outer door handle base](../door-handle-base/) | 51211977669 | 2 | Good | Not started |
| [Inner door handle](../door-handle-inner/) | 51221960829, 51221960830 +2 more | 1 per side | Possible | Not started |
| [Inner door handle trim](../door-handle-inner-trim/) | 51228219023, 51228219024 | 1 per side | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Door lock button](../door-lock-button/) | 51211805643 | 2 | Good | Not started |
| [Door lock rod clip](../door-rod-clip/) | 51228202809, 61131379079 +1 more | 2 of each | Good | Not started |
| [Door buffer](../door-buffer/) | 51211970863 | 4 | Good | Not started |
| [Outer window strip clip](../door-seal-clip/) | 51211977747 | 10 | Good | Not started |
| [Interior mirror stem covers](../mirror-stem-cover/) | 51168194789 | 1 | Good | Not started |
| [Hands-free microphone housing](../hands-free-housing/) | 51448401000, 51448160840 | 1 of each | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [Roof blank cover](../roof-blank-cover/) | 51168398101 | 1 | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [Alarm sensor mount and cover](../alarm-sensor-mount/) | 51448243666, 51448243665 +1 more | 1 of each | Good | Not started |
| [Child seat anchor cap](../child-seat-anchor-cap/) | 51448412060 | 1 | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [Floor mat lock](../floor-mat-lock/) | 51471919171, 51478183011 +1 more | 4 | Good | Not started |

### Seats and steering column

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Seat outer side cover](../seat-side-cover/) | 52108398245, 52108398246 +4 more | 1 per side | Possible | Not started |
| [Seat adjustment button](../seat-switch-button/) | 61318410677, 61318407547 | 2 | Good | Not started |
| [Seat back shell, lower](../seat-back-shell-lower/) | 52108400975, 52108400976 | 2 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Seat back shell, upper](../seat-back-shell-upper/) | 52108400977 | 2 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Seat clip](../seat-clip/) | 52108407659 | 4, plus 2 at the backrest | Good | Not started |
| [Steering column cover, upper](../steering-column-cover-upper/) | 32311091698 | 1 | Good | Draft, not measured |
| [Steering column cover, lower](../steering-column-cover-lower/) | 32311093274 | 1 | Possible | Draft, not measured |
| [Steering column cover clip](../steering-column-clip/) | 51131885399 | 3 | Good | Not started |

### Audio and alarm

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Radio mounting frame](../radio-frame/) | 65121375737, 65128386127 | 1 | Good | Not started |
| [Radio opening cover](../radio-blank-cover/) | 65111384855 | 1 | Good | Not started |
| [Radio support pin](../radio-support-pin/) | 65128370535 | 1 | Good | Not started |
| [Subwoofer box](../subwoofer-box/) | 65108400253 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Alarm spacer](../alarm-siren-spacer/) | 61311387263 | 1 | Good | Not started |
| [Antenna hole plug](../antenna-plug/) | custom | 1 | Good | Printed, on the car |
| [Speaker adapter, custom](../speaker-adapter/) | custom | to be confirmed | Good | Made and working |

### Exterior

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Kidney grille](../kidney-grille/) | 51138397503, 51138397504 +2 more | 1 per side | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Side fender grille](../fender-grille/) | 51132492949, 51132492950 | 1 per side | Possible | Draft, not measured |
| [Roof edge cover](../roof-rail-cover/) | 51138399291, 51138399292 +2 more | 1 per side | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Spoiler sliding piece](../spoiler-sliding-piece/) | 51718407091 | 3 | Good | Not started |
| [Rear side window covering](../rear-side-window-cover/) | 51368399227, 51368399228 | 1 per side | Possible | Not started |
| [Primed body cover](../body-trim-cover-primed/) | 51138412853, 51138412854 | 1 per side | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Windshield cowl cover](../cowl-cover/) | 51318397500, 51318413095 | 1 | Possible | Not started |
| [Front tow hook cover](../tow-cover-front/) | 51118398767 | 1 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Rear tow hook cover](../tow-cover-rear/) | 51128398771 | 1 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Front bumper center grille](../front-bumper-grille/) | 51112268644 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Front bumper spacer](../front-bumper-spacer/) | 51112268675, 51112268676 | 1 per side | Good | Not started |
| [Front plate base](../plate-base-front/) | 51118400068 | 1 | Possible | Draft, not measured |
| [Plate screw cap](../plate-screw-cap/) | 51181813017, 51181823474 | to be confirmed | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [Rear plate light panel](../plate-light-panel/) | 51129071879 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Fuel door hinge](../fuel-door-hinge/) | 51178398168 | 1 | Possible | Not started |
| [Fuel cap holder](../fuel-cap-holder/) | 51177009917 | 1 | Good | Not started |
| [Fuel door and glove box buffer](../fuel-door-buffer/) | 51178153364 | 4: 2 at the fuel door, 2 in the glove box | Good | Not started |
| [Fuel door lock bush](../fuel-door-release-bush/) | 51258410134 | 1 | Good | Not started |
| [Fuel door emergency pull](../fuel-door-emergency-pull/) | 51258234140 | 1 | Good | Not started |
| [Rear wheel housing splash guard](../rear-mudguard-strip/) | 51718400421 | 1 | Possible | Not started |
| [Wheel housing side shield](../wheel-housing-side-shield/) | 51718410029, 51718410030 | 1 per side | Good | Not started |
| [Front bumper side support](../front-bumper-side-support/) | 51118401801, 51118401802 | 1 per side | Good | Draft, not measured |
| [Rear bumper side support](../rear-bumper-side-support/) | 51128397521, 51128397522 | 1 per side | Good | Not started |
| [Bumper cover clamp](../bumper-clamp/) | 51127164686, 51128144769 | 1 | Good | Not started |
| [Rear bumper clip](../rear-bumper-clip/) | 51128399166 | 4 | Good | Not started |
| [Roof rack end cap](../bolt-cap-roof-rack/) | 82719402947 | 4 | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [Wheel center cap](../wheel-center-cap/) | 36136783536 | 4 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Wheel bolt cap](../wheel-bolt-cap/) | 36131180374 | 4 | Good | Not started |
| [Tail light spacer pin](../tail-light-pin/) | 63218399591 | 12 | Good | Not started |
| [Third brake light cover](../third-brake-light-cover/) | 63258355030 | 1 | Possible | Not started |
| [Third brake light clip](../third-brake-light-clip/) | 63258407161 | 3 | Good | Not started |
| [Rear wiper arm cover](../rear-wiper-arm-cover/) | 61628357518 | 1 | Good | Not started |
| [Mud flaps, front](../mud-flaps-front/) | 82169405191 | 1 pair | Good | Draft, not measured |
| [Mud flaps, rear](../mud-flaps-rear/) | 82169405192 | 1 pair | Good | Draft, not measured |

### Engine bay and cooling air

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Original air box](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/oem-airbox/oem-airbox) | 13711406502 | 1 | Possible | Model v0.1.0, not a drop-in yet |
| [Growl air box](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/growl-airbox/growl-airbox) | custom | 1 | Possible | Model v0.4.0, not printed, paused |
| [Air filter frame](../air-filter-frame/) | 13711730895, 13711730896 | 1 each | Good | Not started |
| [Intake suction tube](../intake-suction-tube/) | 13711405831 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Radiator fan shroud](../fan-shroud/) | 17111723031 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Radiator bracket](../radiator-bracket/) | 17111723337, 17111723341 | 2 lower, 2 upper | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Engine cover cap](../engine-cover-cap/) | 11121403345 | 2 | Good | Not started |
| [M-Power engine cover](../coil-cover/) | 11121404466 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Underhood air duct](../underhood-air-duct/) | 51718397357, 51718401824 | 1 per side | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Front bumper air ducts](../front-bumper-air-duct/) | 51712491033, 51712491034 +5 more | 1 each | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Front duct cover](../front-duct-cover/) | 51712494708, 51712494709 | 1 each | Good | Not started |
| [Underbody air duct](../underbody-air-duct/) | 51718398827, 51718398828 | 1 per side | Possible | Not started |
| [Underbody cap](../underbody-cap/) | 51718398551 | 1 | Good | Not started |
| [Headlight cap, low beam](../headlight-cap-low-beam/) | 63128361101 | 2 | Good | Draft shape in [lights](../lights/), not measured |
| [Headlight cap, high beam](../headlight-cap-high-beam/) | 63128361961 | 2 | Good | Draft shape in [lights](../lights/), not measured |
| [Fuse box cover](../fuse-box-cover/) | 61131387613 | 1 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Relay cover](../relay-cover/) | 12631735752 | 1 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Electronics box partition](../e-box-partition/) | 51718401366 | 1 | Good | Not started |
| [Battery positive terminal cover](../battery-terminal-cover/) | 61211385139 | 1 | Good | Not started |
| [Wiper covering cap](../wiper-arm-cap/) | 61618353217, 52108119867 | 1 | Good | Not started |
| [Wiper axle cover](../wiper-axle-cover/) | 61611383432 | 2 | Good | Not started |
| [Belt tensioner pulley cap](../tensioner-pulley-cap/) | 11281727159 | 1 | Good | Not started |
| [Belt idler pulley cap](../deflection-pulley-cap/) | 11281730349 | 1 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Belt drive bolt cap](../alternator-bolt-cap/) | 12311713143 | 1 | Good | Not started |
| [A/C belt pulley cap](../ac-pulley-cap/) | 64551748384 | 1 | Good | Not started |
| [Belt pulley splash disc](../belt-splash-disc/) | 11281730532 | 1 | Good | Not started |
| [Intake manifold cap](../intake-manifold-plug/) | 12421427313 | 1 | Good | Not started |
| [Intake wiring clip](../intake-cable-clip/) | 13311722326 | 1 | Good | Not started |
| [Fuel injector cover](../injector-cover/) | 13541740160 | 1 | Possible | Not started |
| [Injector cover bolt cap](../injector-cover-cap/) | 11121726089 | 2 | Good | Not started |
| [Expansion tank clip cap](../expansion-tank-flap/) | 17111723580 | 1 | Good | Not started |
| [Jump start terminal covers](../jump-post-cover/) | 12421730712, 12421433236 | 1 of each | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Jump start terminal base](../jump-post-base/) | 12421433232 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Alternator air duct cap](../alternator-rear-cap/) | 12311405919 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Electronics box, lower part](../e-box-bottom/) | 12901433118 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Electronics box lid](../e-box-lid/) | 12901406422 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Electronics box fan holder](../e-box-fan-holder/) | 12901433120 | 1 | Good | Not started |
| [Relay box and lid](../relay-box/) | 12521433538, 12521433537 | 1 of each | Good | Not started |
| [Engine computer harness duct](../ecu-harness-duct/) | 12521432785, 12521432781 | 1 of each | Possible | Not started |
| [Engine harness covers](../engine-harness-cover/) | 12521724637, 12521740306 +1 more | 1 of each | Possible | Not started |
| [Diagnostic plug cover and holder](../diagnostic-plug-parts/) | 12521703202, 12521714344 | 1 of each | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [ABS connector cap](../abs-connector-cap/) | 61138373308 | 1 | Good | Not started |
| [Auxiliary fan grille](../aux-fan-grille/) | 64542228434 | 1 | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Auxiliary fan ring](../aux-fan-ring/) | 64548391748 | 1 | Possible | Not started |
| [A/C condenser spacer](../condenser-spacer/) | 64538353083 | 2 | Good | Not started |
| [Hood latch cover](../hood-latch-cover/) | 51718401718 | 1 | Good | Not started |
| [Hood and tailgate stop buffers](../hood-stop-buffer/) | 51248254063, 51718407377 +2 more | 1 or 2 of each | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Hood release cable clamp](../hood-cable-clamp/) | 51231928068 | 2 | Good | Not started |
| [Strut top cap](../strut-top-cap/) | 31311139453 | 2 | Good | Not started |
| [Washer tank cap](../washer-tank-cap/) | 61667467951, 61667264145 | 1 | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Washer tank strainer](../washer-tank-strainer/) | 61661365848 | 1 | Good | Not started |
| [Washer tank fixing button](../washer-tank-button/) | 61661368599 | 1 | Good | Not started |
| [Washer hose fittings](../washer-hose-fittings/) | 61661378617, 61668374371 | 1 T-piece, 2 elbows | Possible | Not started |

### Wiring covers and holders

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Fuse box housing](../fuse-box-housing/) | 61131387614, 61131387590 | 1 of each | Possible | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Fuse box small parts](../fuse-box-small-parts/) | 61138353449, 61131379583 +2 more | 1 of each | Good | Draft shape in the [car model](../m-coupe-master/), not measured |
| [Fuse carrier cover](../fuse-carrier-cover/) | 61138380690, 61138382460 +2 more | 1 | Good | Not started |
| [Front cable cover](../front-cable-cover/) | 61131387095, 61131387096 | 1 per side | Possible | Not started |
| [Control unit support](../control-unit-support/) | 61131387775, 61131387189 | 1 of each | Good | Not started |
| [Rear cable cover](../rear-cable-cover/) | 61138207948 | 1 | Good | Not started |
| [Wheel housing plug box](../wheel-housing-plug-box/) | 61131393782, 61131393789 | 1 per side | Good | Not started |
| [Diagnostic socket bracket](../diagnostic-socket-bracket/) | 61107832041 | 1 | Good | Not started |
| [Plug holders](../plug-holders/) | 61138365536, 61131378908 +28 more | varies | Good | Not started |
| [Cable and hose holders](../cable-holders/) | 61138362786, 61131267476 +26 more | varies | Good | Not started |

### Clips, caps and plugs

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Trim screw cap](../trim-screw-cap/) | 51161949793, 51168398920 +1 more | 2 tailgate, 2 console, some in the dash | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [Trim clips](../trim-clips/) | 51411973500, 51437194187 +9 more | varies | Good | One clip modeled |
| [Expanding rivets and grommets](../expanding-rivets/) | 51471911992, 51111944537 +11 more | varies | Good | Draft shape in [trim parts](../trim-parts/), not measured |
| [Body blind plugs](../blind-plugs/) | 51711904603, 51711911299 +13 more | varies | Good | Not started |
| [Insulation push button](../insulation-button/) | 51481923999, 61131373669 +1 more | varies | Good | Not started |
| [Floor carpet clip](../floor-carpet-clip/) | 51488245867 | 1 | Good | Not started |
| [Key battery cover](../key-battery-cover/) | 51218201225 | 1 per key | Good | Draft shape in [trim parts](../trim-parts/), not measured |
