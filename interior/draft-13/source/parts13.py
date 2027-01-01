"""List of every draft 13 console part: file name, title, pieces, color, material, measured or estimated, source. Writes parts.csv beside the STEP files."""
B='bench photos IMG_1011 to 1016 with matched cameras'
P=[l.split('|') for l in f'''console_shell|Console, one piece with both sides|#3a3b3e|ABS, grained|measured 1 to 2 mm, front walls 3 mm|{B}, scan 162022 for the wall thickness
trim|Shifter and window switch trim (51 16 2 491 396)|#45474b|ABS+PC|measured 0.5 to 1 mm|{B}; loose trims photographed by the shifter trim thread; the rib this car's trim has lost is drawn whole
shift_ring|Chrome ring around the shifter|#d5d8dc|chromed plastic|measured 0.5 mm|{B}
gauge_panel|Gauge, heater and radio panel|#3a3b3e|ABS|measured 1 to 2 mm|{B}
gauge_clamp|Strip that holds the three gauges|#1d1e20|plastic|measured 1 mm, thickness estimated|IMG_1015, 1016
panel_felt|Felt strips on the panel's top edge (2)|#2c3350|felt|measured 2 mm|IMG_1011, 1012
bracket_driver|Steel bracket, driver side (51 16 8 399 499)|#8b9097|painted steel|mirrored from the passenger one, 3 mm|IMG_1015, 1016; no photo of it alone
bracket_passenger|Steel bracket, passenger side (51 16 8 410 192)|#8b9097|painted steel|measured 2 mm, thickness estimated|IMG_0998, 1015, 1016
strap|Steel strap across the console|#b4b7bb|galvanized steel|measured 2 mm|IMG_1015, 1016
strap_clip_nut|Clip nut of the strap|#a9acb0|spring steel|estimated|IMG_1016
bolster_cover_driver|Knee bolster, driver side: leather cover (51 16 2 491 375)|#2b2c2e|leather|measured 2 mm, depth 3 mm|bolster photos, IMG_1013
bolster_cover_passenger|Knee bolster, passenger side: leather cover (51 16 2 491 376)|#2b2c2e|leather|measured 2 mm, depth 3 mm|IMG_1011, 1014
bolster_carrier_driver|Knee bolster, driver side: carrier, drawn unbroken|#333438|ABS+PC|measured 2 to 3 mm, middle post estimated|photos of the broken one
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
console_rear_box|Open box in the rear opening|#2a2b2e|ABS|frame measured 1.5 mm, depth estimated|photo from above'''.split('\n')]
if __name__=='__main__':
    import csv,os
    D='interior/draft13/'; h=set(f[:-5] for f in os.listdir(D+'step'))|{'console_lid'}; n=[p[0] for p in P]
    print('no row:',sorted(h-set(n)),' no file:',sorted(set(n)-h))
    with open(D+'parts.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['file','part','color','material','measured or estimated','source']); w.writerows(p for p in P if p[0] in h)
