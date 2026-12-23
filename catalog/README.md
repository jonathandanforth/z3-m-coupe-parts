# Printable parts catalog

Non-metal parts of the 1999 BMW M Coupe (US, S52) that could reasonably be 3D printed.

122 OEM parts and 1 alternative, covering 278 BMW part numbers. Each part has its own folder with a brief: numbers, sizes to measure, install order and print notes. [parts.csv](parts.csv) has one row per BMW number, for sorting and filtering.

- **Good:** small or simple enough to print as it is.
- **Possible:** probably longer than the 256 mm bed, or a visible surface that needs finishing.
- Suitability is a judgment made before measuring.
- Almost no sizes are published for these parts. Anything unmeasured is a checklist in the part's folder, never a guess.
- Models other people have published are in [existing-models.md](existing-models.md). Look there before starting a part.
- Parts that should not be printed are in [not-for-printing.md](not-for-printing.md).

## OEM parts with alternatives

| OEM part | OEM copy | Alternative | Alternative status |
|---|---|---|---|
| Air box, 13711406502 | [v0.1.0, not a drop-in yet](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/oem-airbox/oem-airbox) | [Growl air box](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/growl-airbox/growl-airbox), custom and louder | v0.4.0, not printed, paused |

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
| [B-pillar trim, upper](../b-pillar-trim-upper/) | 51438400149, 51438400150 | 1 per side | Possible | Not started |
| [B-pillar trim, lower](../b-pillar-trim-lower/) | 51438400117, 51438400118 +2 more | 1 per side | Possible | Not started |
| [C-pillar trim](../c-pillar-trim/) | 51438400151, 51138400152 | 1 per side | Possible | Not started |
| [Pillar trim cover](../pillar-trim-cover/) | 51438401889 | 2 | Good | Not started |
| [B-pillar side covering](../b-pillar-side-cover/) | 51478398019, 51478398020 | 1 per side | Possible | Not started |
| [Joint cover](../pillar-joint-cover/) | 51718398889, 51718398890 | 1 per side | Good | Not started |

### Trunk sides

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Front luggage railing (upper side trim)](../front-luggage-railing/) | 51478400111, 51478400112 +2 more | 1 per side | Possible | Not started |
| [Rear luggage railing (upper side trim)](../rear-luggage-railing/) | 51478400113, 51478400114 +2 more | 1 per side | Possible | Not started |
| [Front luggage side panel](../front-luggage-side-panel/) | 51478400119, 51478401668 +3 more | 1 per side | Possible | Not started |
| [Rear trunk side trim (wheel housing)](../rear-trunk-side-trim/) | 51478399997, 51478401834 +2 more | 1 per side | Possible | Not started |
| [Roller blind support](../roller-blind-support/) | 51478400115, 51478400116 +2 more | 1 per side | Good | Not started |
| [Lashing eye cap](../lashing-eye-cap/) | 51478149010, 51478400799 | 3 | Good | Not started |
| [Trunk side trim support](../trunk-side-support/) | 51478400375, 51478400376 | 1 per side | Good | Not started |
| [Trunk panel locking button](../trunk-locking-button/) | 51468401895, 51468400411 | 6 | Good | Not started |
| [Water channel cover, side](../trunk-water-channel-cover/) | 51498407089, 51498407090 | 1 per side | Possible | Not started |

### Trunk rear and floor

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Tail trim panel](../tail-trim-panel/) | 51478411412, 51478411413 | 1 | Possible | Not started |
| [Loading sill cover](../loading-sill-cover/) | 51478401896, 51478401897 | 1 | Possible | Not started |
| [Loading sill screw cap](../loading-sill-cap/) | 51478401899, 51478401898 | 4 | Good | Not started |
| [Water channel cover, rear](../trunk-water-channel-cover-rear/) | 51498401011, 51498401012 | 1 per side | Possible | Not started |
| [M Mobility kit holder](../mobility-kit-holder/) | 51478411058, 51478411134 | 1 each | Good | Not started |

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

### Luggage cover and storage boxes

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Luggage cover end cover](../roller-blind-end-cover/) | 51478400135, 51478400136 | 1 per side | Good | Not started |
| [Luggage net hook](../roller-blind-hook/) | 51448400407, 51448400408 | 1 per side | Good | Not started |
| [Roller blind spacer](../roller-blind-spacer/) | 11742241414 | 4 | Good | Not started |
| [Rear storage box](../rear-storage-box/) | 51468400131, 51468401711 +2 more | 1 | Possible | Not started |
| [Storage box cover](../stowage-box-lid/) | 51468400412, 51468400413 | 1 | Good | Not started |
| [Storage box cap](../stowage-box-cap/) | 51468401861, 51468401862 | 4 | Good | Not started |
| [Partition side panel](../partition-side-panel/) | 51468400129, 51468400130 +2 more | 1 per side | Possible | Not started |
| [Partition speaker cover](../partition-speaker-cover/) | 51468400235 | 1 | Possible | Not started |
| [CD changer and amplifier trim](../cd-changer-trim/) | 51478407140, 51478407190 | 1 | Possible | Not started |

### Dashboard and vents

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Dash lower trim, driver side](../dash-lower-trim-left/) | 51458399807, 51458399809 | 1 | Possible | Not started |
| [Dash lower trim, passenger side](../dash-lower-trim-right/) | 51458397454 | 1 | Possible | Not started |
| [Pedal area trim](../foot-control-trim/) | 51458397591 | 1 | Possible | Not started |
| [Dash screw cap](../dash-screw-cap/) | 51458399931, 51458399932 +5 more | 3 | Good | Not started |
| [Fog lamp switch cover](../fog-lamp-switch-cover/) | 51458397824, 51458400290 | 1 | Good | Not started |
| [Headlight aim control cover](../headlight-aim-cover/) | 51458397823, 51458400289 | 1 | Good | Not started |
| [Switch covering, left](../switch-cover-left/) | 51458398844 | 1 | Good | Not started |
| [Dash cover](../dash-small-cover/) | 51168104346 | 1 | Good | Not started |
| [Dash spacers](../dash-spacers/) | 51458397897, 51458397895 +2 more | 1 each | Good | Not started |
| [Dash sleeve](../dash-sleeve/) | 51458398753 | 4 | Good | Not started |
| [Defroster nozzle cover](../defroster-cover/) | 64228399935, 64228399936 +2 more | 1 per side | Possible | Not started |
| [Center air vent](../center-vent/) | 64228397713, 64222491576 +4 more | 1 | Possible | Not started |
| [Side air vent](../side-vent/) | 64228397715, 64228397716 | 1 per side | Possible | Not started |
| [Glove box](../glove-box/) | 51458399610, 51458399612 | 1 | Possible | Not started |
| [Glove box hinge pin](../glove-box-pin/) | 51458397589 | 2 | Good | Not started |
| [Glove box catch](../glove-box-catch/) | 51458397597, 51161849472 +2 more | 1 set | Good | Not started |
| [Glove box cover](../glove-box-cover/) | 51168410477 | 1 | Good | Not started |
| [Kick panel](../kick-panel/) | 51438399853, 51438399854 | 1 per side | Possible | Not started |
| [Heater control panel](../heater-control-panel/) | 64118398898, 64118398937 | 1 each | Good | Not started |
| [Heater control knob and ring](../heater-control-knob/) | 64118398837, 64118380216 +1 more | to be confirmed | Good | Not started |

### Center console

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Console lid](../console-lid/) | not confirmed | 1 | Good | Model v0.5.0, test frame fitted, not printed |
| [Cup holder](../cup-holder/) | 51168398250, 51168413622 +1 more | 1 | Good | Not started |
| [Phone connection cover](../phone-connection-cover/) | 51162497214, 51168412639 | 1 | Good | Not started |
| [Rear switch panel](../rear-switch-cover/) | 51168407211 | 1 | Good | Not started |
| [Front console tray](../console-tray-front/) | 51168119624 | 1 | Good | Not started |
| [Rear console tray](../console-tray-rear/) | 51168399088 | 1 | Good | Not started |
| [Console tray frame](../console-tray-frame/) | 51168399321, 51168398836 +1 more | 1 each | Good | Not started |
| [Console switch blank, small](../console-plug/) | 51168400712 | 1 | Good | Not started |
| [Shifter surround](../shifter-surround/) | 51162491396, 51168411423 | 1 | Good | Not started |
| [Shifter covering insert](../shifter-insert/) | 25112491560 | 1 | Good | Not started |
| [Console switch blank, large](../console-cover/) | 51162492136 | 1 | Good | Not started |

### Doors, sills and roof

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Door window channel cover](../door-window-channel-cover/) | 51418397817, 51418397818 | 1 per side | Possible | Not started |
| [Door speaker cover](../door-speaker-cover/) | 51418397539, 51418397540 | 1 per side | Good | Not started |
| [Door coin box](../door-coin-box/) | 51418397813 | 1 | Good | Not started |
| [Door molding](../door-molding/) | 51418398737, 51418398738 +4 more | 1 per side | Possible | Not started |
| [Door covering](../door-covering/) | 51418407767, 51418407768 | 1 per side | Good | Not started |
| [Door screw cover](../door-screw-cover/) | 51411903734, 51418398921 | to be confirmed | Good | Not started |
| [Door trim bush](../door-bush/) | 51418144139 | 2 | Good | Not started |
| [Inner sill strip](../sill-inner-strip/) | 51478399867, 51478399868 | 2 | Possible | Not started |
| [Outer sill cover](../sill-outer-cover/) | 51472493807, 51472493808 | 1 per side | Possible | Not started |
| [Headliner strip](../headliner-strip/) | 51448407654 | 1 | Possible | Not started |
| [Headliner rear corner cover](../headliner-rear-cover/) | 51448400153, 51448400154 | 1 per side | Possible | Not started |
| [Grab handle cover](../grab-handle-cover/) | 51448407626, 51162699051 | 2 each | Good | Not started |
| [Rear speaker cover](../rear-speaker-cover/) | 51442267171, 51442253889 | 2 | Good | Not started |
| [Sun visor bracket](../sun-visor-bracket/) | 51168243576 | 2 | Good | Not started |
| [Interior mirror base cover](../mirror-base-cover/) | 51161954117 | 1 | Good | Not started |

### Exterior

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Kidney grille](../kidney-grille/) | 51138397503, 51138397504 +2 more | 1 per side | Possible | Not started |
| [Side fender grille](../fender-grille/) | 51132492949, 51132492950 | 1 per side | Good | Not started |
| [Roof edge cover](../roof-rail-cover/) | 51138399291, 51138399292 +2 more | 1 per side | Possible | Not started |
| [Spoiler sliding piece](../spoiler-sliding-piece/) | 51718407091 | to be confirmed | Good | Not started |
| [Rear side window covering](../rear-side-window-cover/) | 51368399227, 51368399228 | 1 per side | Possible | Not started |
| [Primed body cover](../body-trim-cover-primed/) | 51138412853, 51138412854 | 1 per side | Good | Not started |
| [Windshield cowl cover](../cowl-cover/) | 51318397500, 51318413095 | 1 | Possible | Not started |
| [Front tow hook cover](../tow-cover-front/) | 51118398767 | 1 | Good | Not started |
| [Rear tow hook cover](../tow-cover-rear/) | 51128398771 | 1 | Good | Not started |
| [Front bumper center grille](../front-bumper-grille/) | 51112268644 | 1 | Possible | Not started |
| [Front bumper spacer](../front-bumper-spacer/) | 51112268675, 51112268676 | 1 per side | Good | Not started |
| [Front plate base](../plate-base-front/) | 51118400068 | 1 | Possible | Not started |
| [Plate screw cap](../plate-screw-cap/) | 51181813017, 51181823474 | to be confirmed | Good | Not started |
| [Rear plate light panel](../plate-light-panel/) | 51129071879 | 1 | Possible | Not started |

### Engine bay and cooling air

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Original air box](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/oem-airbox/oem-airbox) | 13711406502 | 1 | Possible | Model v0.1.0, not a drop-in yet |
| [Growl air box](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/growl-airbox/growl-airbox) | custom | 1 | Possible | Model v0.4.0, not printed, paused |
| [Air filter frame](../air-filter-frame/) | 13711730895, 13711730896 | 1 each | Good | Not started |
| [Intake suction tube](../intake-suction-tube/) | 13711405831 | 1 | Possible | Not started |
| [Radiator fan shroud](../fan-shroud/) | 17111723031 | 1 | Possible | Not started |
| [Radiator bracket](../radiator-bracket/) | 17111723337, 17111723341 | 2 lower, 2 upper | Good | Not started |
| [Engine cover cap](../engine-cover-cap/) | 11121403345 | 2 | Good | Not started |
| [M-Power engine cover](../coil-cover/) | 11121404466 | 1 | Possible | Not started |
| [Underhood air duct](../underhood-air-duct/) | 51718397357, 51718401824 | 1 per side | Possible | Not started |
| [Front bumper air ducts](../front-bumper-air-duct/) | 51712491033, 51712491034 +5 more | 1 each | Possible | Not started |
| [Front duct cover](../front-duct-cover/) | 51712494708, 51712494709 | 1 each | Good | Not started |
| [Front duct bracket](../front-duct-bracket/) | 51712493681, 51712493682 | 1 per side | Good | Not started |
| [Underbody air duct](../underbody-air-duct/) | 51718398827, 51718398828 | 1 per side | Possible | Not started |
| [Underbody cap](../underbody-cap/) | 51718398551 | 1 | Good | Not started |
| [Headlight cap, low beam](../headlight-cap-low-beam/) | 63128361101 | 2 | Good | Not started |
| [Headlight cap, high beam](../headlight-cap-high-beam/) | 63128361961 | 2 | Good | Not started |
| [Fuse box cover](../fuse-box-cover/) | 61131387613 | 1 | Good | Not started |
| [Relay cover](../relay-cover/) | 12631735752 | 1 | Good | Not started |
| [Electronics box partition](../e-box-partition/) | 51718401366 | 1 | Good | Not started |
| [Battery positive terminal cover](../battery-terminal-cover/) | 61211385139 | 1 | Good | Not started |
| [Wiper covering cap](../wiper-arm-cap/) | 61618353217 | 1 | Good | Not started |
| [Wiper axle cover](../wiper-axle-cover/) | 61611383432 | 2 | Good | Not started |

### Clips, caps and plugs

| Part | BMW number | Per car | Suitability | Status |
|---|---|---|---|---|
| [Trim screw cap](../trim-screw-cap/) | 51161949793, 51168398920 | 2 tailgate, 2 console, some in the dash | Good | Not started |
| [Trim clips](../trim-clips/) | 51411973500, 51437194187 +9 more | varies | Good | Not started |
| [Expanding rivets and grommets](../expanding-rivets/) | 51471911992, 51111944537 +8 more | varies | Good | Not started |
| [Body blind plugs](../blind-plugs/) | 51711904603, 51711911299 +13 more | varies | Good | Not started |
