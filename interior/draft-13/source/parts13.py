"""List of every draft 13 console part: file name, title, pieces, color, material, measured or estimated, source. Writes parts.csv beside the STEP files."""
B='bench photos IMG_1011 to 1016 with matched cameras'
P=[l.split('|') for l in f'''console_shell|Console, one piece with both sides|#3a3b3e|ABS, grained|measured 1 to 2 mm, front walls 3 mm|{B}, scan 162022 for the wall thickness
trim|Shifter and window switch trim (51 16 2 491 396)|#45474b|ABS+PC|measured 0.5 to 1 mm|{B}; loose trims photographed by the shifter trim thread; the rib this car's trim has lost is drawn whole
shift_ring|Chrome ring around the shifter|#d5d8dc|chromed plastic|measured 0.5 mm|{B}
gauge_panel|Gauge, heater and radio panel|#3a3b3e|ABS|measured 1 to 2 mm|{B}
gauge_clamp|Strip that holds the three gauges|#1d1e20|plastic|measured 1 mm, thickness estimated|IMG_1015, 1016
panel_felt|Felt strips on the panel's top edge (2)|#2c3350|felt|measured 2 mm|IMG_1011, 1012
bracket_driver|Steel bracket, driver side (51 16 8 399 499)|#8b9097|painted steel|mirror of the passenger side one, moved to its screw hole; the owner confirmed that it is a mirror image|IMG_1015, 1016; no photo of it alone
bracket_passenger|Steel bracket, passenger side (51 16 8 410 192)|#8b9097|painted steel|measured 2 mm, thickness estimated|IMG_0998, 1015, 1016
strap|Steel strap across the console|#b4b7bb|galvanized steel|measured 2 mm|IMG_1015, 1016
strap_clip_nut|Clip nut of the strap|#a9acb0|spring steel|estimated|IMG_1016
bolster_cover_driver|Knee bolster, driver side: leather cover (51 16 2 491 375)|#2b2c2e|leather|measured 2 mm, depth 3 mm|bolster photos, IMG_1013
bolster_cover_passenger|Knee bolster, passenger side: leather cover (51 16 2 491 376)|#2b2c2e|leather|measured 2 mm, depth 3 mm|IMG_1011, 1014
bolster_carrier_driver|Knee bolster, driver side: carrier, drawn unbroken|#333438|ABS+PC|measured 2 to 3 mm, middle post estimated; molded marks placed within 3 mm|photos of the broken one; marks 51 16 8 397 525, 24226 H and the materials read from them
bolster_carrier_passenger|Knee bolster, passenger side: carrier|#333438|ABS+PC|mirror of the driver one, 3 mm|IMG_1014
bolster_stitches_driver|Knee bolster, driver side: seam|#1b1b1d|thread|measured 2 mm|bolster photos
bolster_stitches_passenger|Knee bolster, passenger side: seam|#1b1b1d|thread|measured 2 mm|IMG_1014
gauge_rings|Gauge and heater trim rings, chrome (6)|#d5d8dc|chromed plastic|measured 0.5 mm|photo of another M Coupe; the upper three stay on the heater unit when the console comes out
heater_dials|Heater control dials (3)|#1b1b1d|ABS|measured 0.5 mm|photo of another M Coupe
heater_knobs|Heater control knobs (3)|#232427|ABS|measured 0.5 mm|photo of another M Coupe
heater_markings|Heater dial markings, white|#e6e2d2|print|measured 0.5 mm|photo of another M Coupe
heater_markings_blue|Heater dial marking, blue|#2459c9|print|measured 0.5 mm|photo of another M Coupe
heater_markings_red|Heater dial marking, red|#d0392c|print|measured 0.5 mm|photo of another M Coupe
gauge_markings|Gauge markings|#e8e8e4|print|measured 0.5 mm|photo of another M Coupe, IMG_0989
gauge_needles|Gauge needles and clock hands|#e8502a|plastic|measured 0.5 mm|photo of another M Coupe, IMG_0989
gauge_hubs|Gauge needle covers and clock setting knob|#17181a|plastic|measured 0.5 mm|photo of another M Coupe
gauge_lenses|Gauge glasses (3)|#dfe6ea55|clear plastic|thickness and height estimated|IMG_0989
gauge_backs|Gauge housings, white (clock, voltmeter, oil temperature)|#eeeeea|plastic|measured 1 mm|IMG_1015, 1016, 1009
gauge_terminals|Gauge terminals, studs and nuts|#b9b8b0|tinned brass|measured 1 mm|IMG_1015, 1016
gauge_bulb_sockets|Gauge bulb sockets (3)|#1a1a1c|plastic|measured 1 mm on the oil gauge, same part drawn three times|IMG_1015, 1016
gauge_bulbs|Gauge bulbs (3)|#e8e4d0|glass|estimated|not seen
chime_housing|Warning chime: housing behind the grille|#3a3b3e|PA66-GF50 (molded mark, last digit partly legible)|measured 1 mm, place 3 mm, walls estimated|IMG_0999, 1001, 1009, 1013, 1015, 1016
chime_back|Warning chime: green back|#1f9a78|plastic|measured 1 mm, depth estimated|IMG_1001, 1009
chime_pins|Warning chime: contacts (9)|#d8d0b0|steel|six seen, three under the plug assumed|IMG_1001, 1009
lighter_socket|Cigarette lighter: socket|#c9c6bd|nickel-plated steel|measured 1 mm|IMG_0989, 1015, 1016
lighter_insulator|Cigarette lighter: insulator|#1b1b1d|plastic|measured 1 mm, walls estimated|IMG_1015, 1016
lighter_contact_plus|Cigarette lighter: plus contact|#c9a645|brass|measured 1 mm|IMG_1015, 1016
lighter_contact_ground|Cigarette lighter: ground contact|#c4c6c8|steel|measured 1 mm|IMG_1015, 1016
lighter_spring|Cigarette lighter: clip that holds the element|#b98b4a|bronze|shape from a photo, 2 mm|IMG_0989
lighter_light_ring|Cigarette lighter: light ring|#c6cbc3cc|translucent plastic|measured 1 mm|IMG_1015, 1016
switch_bodies|Dash switches, housings (5): seat heater left, air conditioning with recirculation, rear window, ASC, seat heater right|#2e2f32|PA66|measured 1 mm|IMG_0990, 0993, 0996
switch_pads|Dash switches, press pads|#242528|plastic|measured 0.5 mm, height 1 mm|IMG_0989, 0991 to 0996
switch_symbols|Dash switches, symbols|#f2f0e6|print|measured 0.5 mm|IMG_0989
switch_springs|Dash switches, holding springs (10)|#b9bcc0|spring steel|measured 1 mm|IMG_0990, 0991, 0996
switch_label|Label on the ASC switch (part number and date left plain)|#efeada|paper|measured 1 mm|IMG_0993
window_switch_bodies|Window switches, housings (2) (61 31 8 368 941)|#2b2c2f|PA66|measured with calipers|this car's switch
window_switch_feet|Window switches, yellow feet (2)|#d8b82c|plastic|measured with calipers, clips from a photo|this car's switch
window_switch_caps|Window switches, rocker caps (2)|#2b2c2f|PA66|measured with calipers, hollows from a photo|this car's switch
window_switch_symbols|Window switches, symbols|#f2f0e6|print|from a photo|this car's switch
window_switch_pins|Window switches, contacts|#c9a645|brass|number and place estimated|plug well measured
obd_cover|Diagnostic socket cover (51 16 2 497 214)|#2b2c2e|ABS+PC|outline measured with the print sheet, back 0.5 mm|IMG_1009, 0977
obd_cover_strap|Strap of the diagnostic cover|#1b1c1e|plastic|estimated|IMG_1009
obd_socket|Diagnostic socket, 16 pins|#1b1c1e|plastic|standard shape, place 3 to 5 mm|IMG_0977, SAE J1962
obd_socket_pins|Diagnostic socket, contacts|#c9a645|brass|which pins are filled is partly a guess|not seen
obd_holder|Holder of the diagnostic socket|#c0c3c6|galvanized steel|upper tab seen, rest estimated|IMG_0977
obd_holder_screw|Screw of that holder|#d8d9dc|steel|estimated|IMG_0977
console_grille|Grille in front of the warning chime (51 16 8 398 996)|#2f3032|plastic|face and slots measured 0.5 mm, collar and hooks estimated|IMG_1013
console_insert|Storage box, two cup holders and coin dish, one piece|#26272a|ABS|measured 1 to 1.5 mm; cup depth, underside and driver's end estimated|five close-up photos solved together with the caliper sizes of lid and hinge rod
cupholder_lid|Cup holder lid|#1d1e20|ABS|outline measured 1 to 1.5 mm; hinge plates inside estimated|five close-up photos solved together with the caliper sizes of lid and hinge rod
console_lid|Storage lid (the owner's printed replacement, version 0.7.9 outside shape, no badge; STL only)|#232426|printed ASA|caliper 0.5 mm|console lid design
cupholder_hinge_rod|Hinge rod of the cup holder lid|#b9bdc2|steel|place 1.5 mm, diameter estimated|photo of the open cup holder
storage_hinge_rod|Hinge rod of the storage lid, 3.11 mm|#b9bdc2|steel|caliper|owner's reading
storage_hinge_sleeve|Sleeve on that rod, 6.32 mm|#151515|plastic|caliper|owner's reading
lid_rubber_rings|Rubber rings that hold both lids on their rods (4)|#1b1b1c|rubber|measured 1 mm on the storage lid, 2 mm on the cup lid|close-up photos of the hinges
lid_bumpers|Rubber bumpers under the lids (3)|#141414|rubber|measured 0.5 mm|close-up photos
storage_loose_tray|Loose tray in the storage box|#3a3c40|ABS|5 mm; the owner's has a broken piece, drawn whole|one photo of it out of the box
storage_fleece|Fleece on the floor of the storage box|#1a1a1c|fleece|edges seen, thickness estimated|photo from above
coin_dish_plug|Rubber plug in the coin dish|#1a1a1b|rubber|diameter 0.5 mm, underside estimated|photo from above
console_rear_screw|Screw under the plug, T27, with washer|#8f9296|steel|drive named by the owner, rest estimated|not seen
insert_screws|Screws of the storage box (2)|#8f9296|steel|place from the console, screw estimated|not seen
hazard_switch_cap|Hazard warning switch: cap|#232427|plastic|measured 1 mm|photos from above and from the front
hazard_switch_symbol|Hazard warning switch: printed triangle|#c0392b|print|measured 0.3 mm|same
hazard_switch_body|Hazard warning switch: body|#1b1c1e|plastic|estimated|not seen
hazard_switch_pins|Hazard warning switch: contacts|#c9a645|brass|estimated|not seen
console_rear_box|Open box in the rear opening|#2a2b2e|ABS|frame measured 1.5 mm, depth estimated|photo from above
door_coin_box|Coin holder in the driver's door pocket (51 41 8 397 813)|#26272a|ABS|measured 1 mm|photos of the loose part
door_coin_box_lid|Coin holder: lid|#26272a|ABS|measured 1 mm|photos of the loose part
door_coin_box_spring|Coin holder: springs under the coins|#b9bcc0|spring steel|seen, 1 to 2 mm|photos of the loose part
quarter_trim|Padded side trim along the side glass, front piece (left; the right one is its mirror image), rib lowered to clear the cargo cover|#2a2b2d|vinyl over foam|rib measured, panel 1 to 3 cm|cargo cover design, draft 12
handbrake_lever|Handbrake lever, pressed steel (drawn with the brake on; it turns about the axle)|#2a2b2d|steel, black|measured 2 to 3 mm; the front part inside the grip is estimated|IMG_0985, 0986, 0987; scans 152141, 161525
handbrake_pins|Handbrake: hollow axle, pawl pin and rivet|#b9bcc0|steel|measured 2 mm|IMG_0986, 0987
handbrake_cable_plate|Handbrake: plate that pulls both cables|#3a3b3d|steel|measured 2 mm|IMG_0985, 0986
handbrake_cable_nuts|Handbrake: adjusting nuts (2) and lock nuts (2)|#c9ccd0|steel, zinc|measured 1 mm|IMG_0985, 0986
handbrake_cable_ends|Handbrake: threaded ends of the two cables|#c9ccd0|steel, zinc|diameter 0.5 mm, thread standard M6|IMG_0985, 0986
handbrake_cable_tubes|Handbrake: guide tubes of the two cables|#1c1d1f|steel, black|upper part 2 mm, lower part estimated|IMG_0985, 0987
handbrake_base|Handbrake: base with the toothed segment (34 41 1 158 013)|#8e9194|steel|outline 2 to 4 mm; teeth and pawl slot not visible, drawn from how it must work|IMG_0986, 0987; BMW repair manual
handbrake_base_bolts|Handbrake: bolts of the base (2)|#c8b36a|steel, yellow zinc|front one 1 mm, rear one 3 mm|scan 161525, IMG_0987
handbrake_switch|Handbrake warning light switch|#e6e4da|plastic|measured 2 mm|IMG_0985, 0987
handbrake_switch_contacts|Handbrake warning light switch: contacts|#c9a645|brass|measured 2 mm|IMG_0987
handbrake_grip|Handbrake grip, leather over a hard core|#2b2c2e|leather|measured 2 mm, underside 4 mm|two close-up photos with solved cameras
handbrake_button|Handbrake release button|#1b1c1e|plastic|measured 1 mm, hidden part estimated|two close-up photos with solved cameras
handbrake_boot|Handbrake boot: sleeve and large panel (wrinkles left out)|#2b2c2e|leather|outline 3 mm, folds 5 mm|two close-up photos with solved cameras
handbrake_boot_cuff|Handbrake boot: rolled cuff behind the grip|#2b2c2e|leather|measured 3 mm|two close-up photos with solved cameras
handbrake_boot_frame|Frame that holds the boot in the console|#1b1c1e|plastic|estimated from the slot, the four clip places and the tongue seat in the console|IMG_1011 to 1014
handbrake_stitching|Handbrake: stitching on grip and sleeve|#3a3b3e|thread|seam lines 2 mm, stitch length 0.5 mm|two close-up photos with solved cameras
shift_lever|Gear shift lever, bare|#b08d57|steel, yellow zinc|measured 2 mm; below the boot estimated|scans of 27 and 31 December
shift_dust_boot|Gear shift dust boot|#26282a|rubber|measured 2 to 3 mm, inside estimated|scans of 27 and 31 December
shifter_foam|Foam under the leather shifter boot|#3c3d40|foam|estimated: named by the owner, never photographed|space between the two boots
shifter_boot|Leather shifter boot, two panels (wrinkles left out)|#2b2c2e|leather|outline 1 mm, hang 5 mm|first scan of 27 December
shifter_boot_stitching|Leather shifter boot: two double seams|#3a3b3e|thread|seam lines 5 mm|first scan of 27 December
tunnel_carpet|Carpet of the transmission tunnel with its openings|#26272b|carpet|openings 3 to 5 mm, flanks 2 mm|scans of 27 and 31 December
tunnel_carpet_shifter_panel|Loose carpet piece round the shifter|#26272b|carpet|cut line 3 mm; its rear edge lies under wires and is estimated|scan of 31 December
plug_clock|Plug of the clock, two flat contacts (X1155)|#2b2c2f|plastic|outside 2 mm, inside estimated|IMG_0999, 1003, 1006; BMW Z3 wiring manual 1999
plug_gauge_lamps|Lamp plugs of the clock and the oil gauge (X9003, X9002)|#1b1b1d|plastic|outside 2 mm, inside estimated|IMG_1002, 1003; BMW Z3 wiring manual 1999
plug_gauge_lamp_natural|Lamp plug of the voltmeter|#ece8da|plastic|outside 2 to 3 mm|IMG_0998, 1009
plug_oil_gauge|Plug of the oil temperature gauge, three contacts (X10059)|#1b1b1d|plastic|contact places 1 mm, outside 2 to 3 mm|IMG_1002, 1015, 1016; BMW Z3 wiring manual 1999
plug_clear_sleeves|Clear sleeves over single contacts: voltmeter (2), lighter ground (1)|#d8e0e2|clear plastic|measured 1 to 2 mm|IMG_0998, 1004, 1005
plug_lighter_plus|Plug on the lighter's plus contact (X531)|#ece8da|plastic|measured 1 to 2 mm|IMG_0998, 1009; BMW Z3 wiring manual 1999
plug_lighter_lamp|Lamp holder of the lighter's light ring (X532)|#1b1b1d|plastic|fits the trim's tube, rest estimated|IMG_0998; BMW Z3 wiring manual 1999
lighter_lamp_bulb|Bulb of the lighter's light ring|#e8e4d0|glass|estimated|none
plug_terminals|Flat female contacts inside the plugs (16)|#c9c8c0|tinned brass|standard 6.3 mm type, shape estimated|IMG_1004, 1009
plug_seat_heater_frames|Yellow frames in the backs of the seat heater switches (2)|#f0c814|plastic|outside 1 to 2 mm|IMG_0991, 0996
plug_seat_heater_carriers|White contact carriers inside them (2)|#ece9df|plastic|estimated, only seen through the slots|IMG_0991
plug_seat_heater|Dark red seat heater plugs, six contacts (X651, X658)|#7c1f35|plastic|outside 2 mm, inside estimated|IMG_0991, 0996, 0998; BMW Z3 wiring manual 1999
plug_ac_switch|Plug of the air conditioning and recirculation switch, eight contacts (X18349)|#1b1b1d|plastic|length 2 mm, rest estimated|IMG_0990, 0998; BMW Z3 wiring manual 1999
plug_rear_window_switch|Plug of the rear window heater switch, eight places, five used (X898)|#1b1b1d|plastic|estimated|BMW Z3 wiring manual 1999
plug_asc_switch|Blue plug of the ASC switch, four contacts (X2227)|#2f6fc4|plastic|outside 2 mm|IMG_0993, 0998; BMW Z3 wiring manual 1999
plug_window_switches|Yellow plugs of the window switches, four contacts (X316, X324)|#f0c814|plastic|fits the measured well in the switch, rest estimated|scan of 27 December; BMW Z3 wiring manual 1999
plug_hazard_switch|Red plug of the hazard switch, five round contacts (X516)|#b8202a|plastic|estimated|IMG_0985, 0986; BMW Z3 wiring manual 1999
plug_chime|Cream plug of the warning chime, three contacts (X522)|#e9e2c4|plastic|outside 2 mm|IMG_1001, 1009; BMW Z3 wiring manual 1999
plug_handbrake_switch|Sleeve on the contact of the handbrake warning switch|#ece8da|plastic|estimated|IMG_0985, 0987
plug_wires_brown|Wires: brown sleeves (ground)|#6b4226|PVC|colors and sizes from the wiring manual; the way they lie is free|BMW Z3 wiring manual 1999, photos
plug_wires_red|Wires: red sleeves and stripes|#c8161d|PVC|as above|BMW Z3 wiring manual 1999, photos
plug_wires_green|Wires: green sleeves and stripes|#1f8a4c|PVC|as above|BMW Z3 wiring manual 1999, photos
plug_wires_grey|Wires: grey sleeves (lighting)|#8b8d90|PVC|as above|BMW Z3 wiring manual 1999, photos
plug_wires_violet|Wires: violet sleeves and stripes|#6d3f97|PVC|as above|BMW Z3 wiring manual 1999, photos
plug_wires_yellow|Wires: yellow sleeves, stripes and bands|#e8c21a|PVC|as above|BMW Z3 wiring manual 1999, photos
plug_wires_black|Wires: black sleeves and stripes|#161616|PVC|as above|BMW Z3 wiring manual 1999, photos
plug_wires_white|Wires: white sleeves, stripes and bands|#f2f1ec|PVC|as above|BMW Z3 wiring manual 1999, photos
plug_wires_blue|Wires: blue sleeves and stripes|#2357b8|PVC|as above|BMW Z3 wiring manual 1999, photos
plug_wires_copper|Wires: copper cores (62)|#c77b45|copper|thin-wall car wire, standard sizes|BMW Z3 wiring manual 1999
plug_wire_tape|Cloth tape round each wire bundle (16)|#222226|cloth tape|estimated|IMG_1002 to 1006
trim_screws|Screws of the shifter trim (4)|#1d1e20|black steel|heads measured 1 mm, length estimated|IMG_1015, 1016
gauge_clamp_screws|Screws of the gauge strip (2)|#1d1e20|black steel|heads measured 1 mm, length estimated|IMG_1015, 1016
panel_top_screws|Screws beside the radio's upper corners, into the dash (2)|#1d1e20|black steel|holes measured, screws estimated|holes on IMG_1011, 1012; the owner took them out
shift_ring_screws|Screws of the chrome ring (10)|#d5d8dc|chromed steel|heads measured 0.5 mm, length estimated|IMG_1011, 1012
shift_ring_clips|Spring clips of the shifter trim, they hold the boot (7)|#c9ccd0|spring steel|places measured 1 mm, shape of the tongue estimated|IMG_1015, 1016
bolster_sticker|Oval paper sticker inside the knee bolster, driver side, handwriting left out|#e9e9e4|paper|20.6 x 17.4 mm, 1 mm; thickness estimated|photos of the broken one
bolster_screws|Screws of the knee bolsters, from inside (6)|#1d1e20|black steel|heads measured 1 mm on the passenger side, driver side mirrored|IMG_1015, 1016
footwell_screws|Screws in the footwells (4)|#1d1e20|black steel|holes measured, screws estimated|the owner's account; holes on IMG_1013, 1014
rear_side_screws|Screws at the rear end, one each side (2)|#1d1e20|black steel|holes measured, screws estimated|IMG_1013, 1014
tray_screw|Large gold screw in the tray, into the tunnel|#c9a24a|zinc plated steel|head measured 0.5 mm, length estimated|IMG_0985, 0986
tray_screw_washer|Washer of the large tray screw, 15 mm|#c9a24a|zinc plated steel|measured 0.5 mm|IMG_0985, 0986
strap_screw|Screw of the steel strap, in the tray|#c9a24a|zinc plated steel|head measured 0.5 mm, length estimated|IMG_0985
strap_screw_washer|Washer of the strap screw, 12 mm|#c9a24a|zinc plated steel|measured 0.5 mm|IMG_0985
tunnel_screw_tab|Yellow tab with a nut on the tunnel, under the large tray screw|#e3b52c|painted steel|estimated, only its edge shows|IMG_0985
rear_bracket|Grey bracket under the rear opening (fixed to the car, stays when the console comes out)|#9a9da1|plastic or painted steel|lower edge and holes measured 2 to 3 mm; upper edges and thickness estimated|IMG_0985, 0987; not on the bench photos
rear_bracket_screws|Screws through the grey bracket, tips forward (2)|#5d5a54|steel|tips measured 2 mm; heads hidden, estimated|IMG_0985, 0987
tray_felt|Felt angles in the tray, floor and wall (2)|#7f98a6|felt|measured 1 mm, thickness estimated|IMG_0985, 0986, 1011; the torn front ends are drawn whole
tray_spring|Flat spring over the step in the tray floor|#b9bcc0|spring steel|measured 0.5 mm, thickness estimated|IMG_0985, 1011
wall_patch|White cloth patch inside the driver's wall|#e4e4ea|cloth or foam tape|outline measured 5 mm, thickness estimated|IMG_1015, 1016
wall_sticker|Round green sticker inside the driver's wall|#63b18d|paper|measured 2 mm|IMG_1016
bolster_foam_blocks|Foam blocks behind the rear end of the knee bolsters (2)|#232427|foam|drawn pressed together as in the car, 5 mm thick, 3 mm; passenger one mirrored|IMG_1013'''.split('\n')]
if __name__=='__main__':
    import csv,os
    D='interior/draft13/'; h=set(f[:-5] for f in os.listdir(D+'step'))|{'console_lid'}; n=[p[0] for p in P]
    print('no row:',sorted(h-set(n)),' no file:',sorted(set(n)-h))
    with open(D+'parts.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['file','part','color','material','measured or estimated','source']); w.writerows(p for p in P if p[0] in h)
