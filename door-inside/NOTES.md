# Design notes

Written while the parts were drawn, newest first. Folders and pictures named here that are not in this repository hold other people's photos and are not shared.

Left door; the right one is its mirror image. Axes as in the master car.

- parts.csv, stl/, step/: 59 parts in the master's hand-in format. `replaces` names the master's parts they take over.
- identified-parts.csv: everything made out in the door photos, with BMW numbers where found.
- source/: scripts. Order: shell.py, export.py (runs hw.py, more.py), soft.py, seams.py, move20.py, latch24.py, shstep.py, check.py, swing.py, page.py, pack.py.

## Sources and accuracy
- Four photos solved together (source/ba4.py, marks in source/marks-four-photos.csv, cameras in source/cams4.npz): a bare black left Z3 door, a whole bare yellow M Coupe door, and the left and right doors of a yellow 1999 M Coupe (https://bringatrailer.com/listing/1999-bmw-m-coupe-97/).
- Four photos of a bare yellow M Coupe door being restored: hinges, folded edge, drain pockets and slots, corners.
- Same pressing: the drain pockets, triangular pressing and latch notch match. The glass in the black door's photo has the roadster's rounded corner and was not used.
- Most marks agree within 5 pixels; Y and Z of the main steel about 1 cm. Depth (X) is weaker, give or take 8 mm: see draft 1.4.
- Reference model only. Don't make hinges, latch, striker, check strap, beam or airbag mounts from it for a car.

## New in draft 2.4: door latch redrawn, claw as its own part (59 parts)
- From two photos of a yellow M Coupe with its doors open (0428 and 0459, link above), which look straight into the latch. Cameras as solved before; each point read in both photos (source/lt.py), 2 to 3 mm.
- Opening in the steel: leans with the door's rear edge, front edge Y 1873 to 1881, Z 553 to 587 in front, 548 to 584 behind. Its upper rear corner is 3 mm higher than in the photos, so that the wedge clears it.
- Latch mouth: floor climbs from Z 553 at the cabin side to 563 at the pin, as the wedge does; roof Z 587. Face plate tilted like the rear wall. Case inside the door and its size: not seen.
- door_latch_claw: its tooth hangs into the mouth from above, right in front of the face plate, tip at Z 561 in the photos. In the files the claw is swung UP (door shut). Door open: turn it -33.5 degrees about (727, 1915.54, 588.2), axis (-0.23146, 0.96035, -0.15543). Pivot assumed.
- OPEN: how the claw holds the pin. No photo shows it, and the wedge fills the mouth up to the pin, so no tooth is drawn closed around it.
- Striker, gasket and plate are the car model's of 1 January, pin and screws included. The car model keeps its own.
- Checked (source/lc.py): shut, the door parts touch neither pin nor wedge; swinging, the steel passes the wedge with 0.2 mm at 1.5 degrees, 0.4 mm or more elsewhere. Shut, the steel touches the car model's post by 0.1 cc and presses its door seal.

## New in draft 2.3: room for the door panel's map pocket
- Changed parts: door_shell, door_insulation (door_sealant and door_spot_welds follow by 1.5 mm at most). Hinges, latch and everything else as in 2.2.
- The heights of the steel's ridges were never measured, only their places: photos show them from the front. They were 5 to 8.5 mm and the map pocket hit them. Now 3 mm: the ridge at Z 494 to 514 (Y 972 to 1232), the two upright ones below it, and the rim around the lower front opening.
- The foam sheet lies back against the steel behind the pocket, up to 9 mm further out (Y 1098 to 1280, Z 404 to 540).
- The steel's recess itself stays 18 mm behind the raised face: the photos support that, and the window lifter's plate is bolted on right behind it (X 710.6, from Z 499 up and Y 1095 back).
- map-pocket-limits-2.3.txt: X of the first thing behind the pocket at every 15 x 8 mm (s steel, f foam, c spring clip, b sealing bead). The grid misses one small thing: the window lifter's nut stands in to X 693 at Y 1110 to 1124, Z 510 to 524.

## New in draft 2.2: refitted to the car model's newest door and fender
- CORRECTION to 2.1: its swing was checked with an older, flatter door skin (draft stage of December). The car model's newest skin (stage-2027-01-01-front-and-arches/stl/door.stl) stands 16 to 20 mm further out at the front edge, and with it the 2.1 hinge line met the fender past 57 degrees.
- Lower pin X 772, Y 853 at Z 441: the outer end of what the close-up of the bare hinge allows (X 767 to 773, Y 848 to 853).
- Upper pin X 770, Y 855 at Z 680. Its barrel is hidden in every photo: this place is CHOSEN so that the door clears the fender, not measured. The line now leans 0.7 degree instead of 2.3, nearer to the 1 degree the photos hint at.
- Upper steel seat X 780 (was 769), to carry that hinge. The lower seat stays at 786.5.
- Axis for the swing: through (772, 853, 441), direction (-0.00837, 0.00837, 0.99993). The strap turns about a parallel line through 724, 879, 625 at 0.96 of the door's angle.
- Door steel's ledge and the folded skin edge now follow the newest skin: up to 15 mm further out. Clips, latch, window lifter and the cabin side stay, latch, its screws, lock motor and rear spot welds within 2 mm.
- Check strap 6 mm longer at its hidden end, slot, roller box and gasket opening 3 to 4 mm wider, so that it runs free to 68 degrees.
- Checked with source/sw21.py, newest skin with side_panel, hood and gill of stage-2027-01-01-doors-and-gill-flank. Gap to the fender: 6 mm at 57 degrees, 3.7 at 62, 2.1 at 65, 0.4 at 68. Parts of the hinge: no contact. At 5 to 8 degrees the front edge passes the gill at Z 610 to 640 with no gap (contact 0.1 mm deep or less): door and gill come from two different stages, so check it again with a matching pair.
- front-edge-sections-2.2.png: cuts through the front edge at Z 415, 441, 550 and 680.

## New in draft 2.1 (pin places and swing check replaced by 2.2): hinge line moved outward, door opens to 68 degrees
- Lower pin X 769, Y 851.5 at Z 441 (was 755, 846). Measured on the close-up of the bare lower hinge: camera fitted again to plate, studs and nuts, then the 17 mm bore put on the height where the leaf's edge meets the barrel. Six runs with different assumptions give X 767 to 773, Y 848 to 853, and two chords of the bore agree within 0.5 mm, as a true circle must. Scripts: source/bar.py, bar2.py, bar3.py.
- Both photos of a yellow M Coupe with its door open (0428, 0459) agree: the old place would show the knuckle where the photos show a flat tongue.
- Upper pin X 759.5, Y 851.5 at Z 680. NOT measured: its barrel is hidden in every photo. It is the furthest out that clears the steel seat at X 769. So the hinge line leans 9.5 mm inward over 239 mm, 2.3 degrees. The photos hint at a lean in this direction of about 1 degree. The door's rear end rises about 35 mm when open.
- Axis for the swing: through (769, 851.5, 441), direction (-0.03972, 0, 0.99921). The strap turns about a parallel line through 724, 879, 625.
- The line (747, 870) suggested by the car model model does not fit: on the close-up it misses the bore by 12 pixels at best, whatever height or bore size is tried, and it would put the pin 4 mm from the nut line, where the photo shows about 22 mm.
- Construction corrected: the door's barrel (Z 428 to 454, upper 667 to 692) STANDS ON one knuckle of the post half (Z 409 to 427, upper 647 to 666). It was a fork around the barrel. Bushes in the bore added; pin 12 mm assumed.
- Lower plate shifted 1 to 3 mm rearward relative to its nuts, as the close-up shows.
- Wiring connector 28 mm wide, X 743.4 to 771: clears the car model's newest post and the swinging door.
- Checked with source/sw21.py against side_panel, hood and gill of stage-2027-01-01-doors-and-gill-flank: no contact from 2 to 68 degrees, but with an older door skin: see the correction in 2.2.

## New in draft 2.0: door steel 1.5 percent longer, as agreed with the car model and the interior
- LOAD THE WHOLE SET AS IT IS. No offsets on top: the car model's places of 2027-01-01 are in these files.
- Why: the steel between the skin's lower corners came out 1008 mm long, the car's skin is 1023 mm. At the front the owner's scan confirms the old place, so the door is stretched, not shifted.
- Steel, sealant, insulation and loom: rearward 14 x (Y - 900) / 975, nothing ahead of Y 900, easing to nothing at Y 1903 to 1949. Up 4 x (Y - 900) / 975, fading out at the lower edge below Z 345 to 300. The height is the weakest number.
- Latch, its screws, lock motor, rod and handle rod end: 14 back, 9.5 up. Latch opening now about Y 1879 to 1904, Z 552 to 584. Other small parts moved by their own place.
- Unchanged: folded edge, hinges, strap box, gasket and screws, impact beam, glass guides, front cap.
- Check strap pivot X 724, Y 879, Z 625 (was 716, 866); strap 114 mm behind the pivot; bracket on the post's rear face from Y 865.4; cover X 696 to 752, Y 865.6 to 886, with clearance for strap and pin. Bracket and pin in the car model stood at Z 633: 625 is right.
- Wiring connector 32 mm wide (was wider), at X 742 to 775, Y 844 to 853, Z 503 to 616, so that it clears the shut door. Boot redrawn to it.
- door_striker is the car model's f_striker shape, turned 7 degrees and moved 5, 2.6, 12 mm. The car model keeps its own, so don't load both.
- Side airbag's lead follows the steel's lower edge of the opening.
- Checked with source/check20.py and sw2.py: opens 0 to 67 degrees. Left over: striker in the latch 0.48 cc when shut (X 676 to 715, Y 1895 to 1901, Z 564 to 582), rubber boot against the steel 0.09 cc. Against car model parts: post hinge half 6.35 cc in its hinge post, door seal squeezed 10.2 cc.
- OPEN: 25 mm doubt in depth at the latch end; gap between pull handle nut (1286.5/673.6) and the handle's lug; height of the handle frame.
- Car model only, 2027-01-01: the latch has a slot where the striker enters; panel, insulation, sealant and shell are cut clear of the latch, hinge post and new window seal. Fitted files: m-coupe-master/stage-2027-01-01-doors-and-gill-flank/stl/. Start the next draft from these.
- The next change of fender or skin needs a new swing check and a new folded edge.

## New in draft 1.9: checked against the door cards of interior draft 12
- door_front_cap redrawn, front end moved from Y 862 to 880: now Y 880 to 938, Z 757 to 808. It fits both yellow doors within about 3 mm. the owner's scan reads its top 5 to 10 mm higher. Depth and back side assumed. No other part changed.
- The two front clip holes stay at 924/554 and 937/412: black door 929/552 and 938/409, red door 925 and 937. Interior then stretched its card by 1.5%: clips 924/554 and 936/412 sit in the holes, front edge Y 904.
- Overlaps with the new interior parts: tweeter carrier (fixed by interior), door wiring 0.2 cc in the steel, OPEN: sill tread 0.6 cc in the shut door at Y 1760 to 1809, Z 300 to 390. Interior was told.

## New in draft 1.8: the owner's own car, scan of 29 December
- Source: the scan with the driver's door open, placed with interior/source/overlay/scan-2026-12-29-1907.json, door turned shut by 46.2 degrees. Scale to about 1.5%.
- Check strap, pin, bracket, cover, gasket, roller box and slot lowered 9 mm, Z 634 to 625. Scan 620 to 626, yellow M Coupe 627, black door 626.
- New part door_check_bolts: two hex screws in the front wall, 24 mm above and below the strap. Size assumed.
- door_check_guard (rubber flap) removed: it is on the black Z3 door only. Delete it from the car model.
- Agrees with the scan: the step from the hinge seat to the steel face at the front end (5 to 10 mm), hinge nuts (within 7 mm), wiring boot.
- Steel's front corner checked again with source/front_edge.py: model Y 897 to 901; both yellow M Coupe doors 897 to 904, black door 889 to 894, the owner's scan 893 to 901. It stays. The card was 2 cm too far forward and was moved in interior draft 12 (front edge Y 917, then 904).
- NOT settled: the 25 mm at the latch end. The scan stops at about Y 1130.

## New in draft 1.7: pull handle nut and rear clips
- Pull handle nut (door_pull_nut) now sits over the round hole at 1281/672, clipped through the square hole beside it. The black door shows it there (1287/676); on the red door it had turned down to 1294/654. The handle's lug, taken at the depth of the steel, comes out at 1273/679, so the gap would be about 10 mm. OPEN: the loose handle's photo suggests that the lug stays level with the rim, at card depth; then its hole is at 1256/679 and about 25 mm remain. How the screw bridges the depth is not seen.
- Sixth clip 1793/542 (was 1806/535): red and black door solved together 1794/538, loose cards 1791/544, close-up of an airbag card 1792/543. Seventh 1847/690: card 1844/689, bare doors 1850 to 1860/694. Both bare doors have this seventh hole. Shallow round seats added around both. Small holes and slanted pressing near them moved about 20 mm forward too.
- Skin (car model's part) against up to four photos of a bare yellow door: lower front corner belongs at Y 831 (now 825), lower rear corner at Y 1839 (now 1848), both at Z 298 to 299.
- OPEN, depth at the rear: the red and black door only agree if the steel's upper rear part (Y 1790 to 1860, Z 540 to 700) stands about 25 mm further inboard than here (source/red/rear4.py). Lower down (Y 1806, Z 416) four photos confirm the present depth. Not changed; a tape measure between the closed doors near the latch would settle it. Against it: a close-up of a card's back shows both rear clip seats in one flat plane, so no step between them.


## New in draft 1.6: door cards, red door, white and blue roadster
Scripts: source/card, source/red, source/white.
- Red right Z3 door (25 marks, points left out land 4.8 mm off, median; worst 11): every opening redrawn. Large opening's upper edge raised 5 to 10 mm between Y 1230 and 1350. Handle window Y 1419 to 1473, Z 620 to 655. Shelf along the top with an upright rim, notch at Y 1243 to 1271. Front oval at 951/729, opening 1174 to 1200 x 730 to 757, shelf hole 1812/768, fourth tab at 1703/457.
- Card clips (Y/Z): 924/554, 937/412, 1324/402, 1477/402, 1620/404 confirmed within 3 mm. Sixth now 1806/535. Seventh 1849/690, only on cards with a side airbag.
- White roadster, both doors open: solved as one pair; median miss 4 to 5 pixels, about 5 mm. Doors stand open 67 degrees, give or take 2. So the model now opens to 67.
- Check strap: pin X 716, Y 866 (was 746, 816), Z 625 since draft 1.8, about 1 cm. Two rays gave X 712, Y 882; Y was moved forward so that it clears the shut door. The strap then slides 48 mm and stands 70 mm out at 67 degrees, which matches the 75 mm seen on the black door. Slot, gasket, roller box, flap, bracket and cover moved with it.
- Post hinge halves 7 mm further inboard, wiring connector 5 mm further inboard, for the wider swing.
- New parts: door_side_airbag_case (stand-in outline, replaces the car model's case), door_airbag_lead, door_airbag_plug, door_handle_nut, lifter_leg, door_label. Impact beam is body colour.
- Moisture barrier 51488410037 / 038 is white foam (blue roadster). Older cars had a plastic sheet.
- Shared with the coupe by BMW number: door shell (41510307022 fits roadster and coupe), check strap 51218397708, barrier. NOT shared: door glass (51328397627 is roadster only) and fixed front window (coupe 51328399301, roadster 51328410161).
- Roadster glass measured for comparison only: raised door glass front top corner Y 1359, Z 1142; top edge Z 1149 to 1157; rear edge Y 1949 to 1973.

## Fits, draft 1.6
- Opens to 67 degrees clear of every part here. With the car model's fender and inner sill: skin into fender from 62 degrees, 1.3 cc at 67; inner sill 0.05 cc at 67. Those belong to the car model.
- Rubber cover of the strap bracket 0.8 cc into the footwell side trim, which reaches too far outboard there.
- Side airbag case no longer touches the steel.

## Open after draft 1.6
- Blue roadster: too little steel shows to match a camera. It seems to have an extra opening where ours is closed; not copied.
- Skin's lower front corner about 6 mm outside the photographed edge (car model's part).

## New in draft 1.5: every photo laid over the model
Seven photos solved together (source/ba9.py, cameras in source/cams7_good.npz, overlays drawn by source/rend.py, flattened to scale by orth.py). Fitted points sit 0.3 to 2 mm off; ten points left out of the solve land 2 to 8 mm off (ho.py). Results line by line: ../overlay-check/views/doors.csv.
- Depth confirmed: the clip holes on the raised face come out at X 690 to 693, against 691 in the model. Its upper rear part is still weak (9 mm).
- Hinges: 65 x 30 mm leaf under a 6.5 mm clamp plate, 23 mm barrel with a flat tail. Upper centre Z 675 (was 678), nuts on Y 874 and 879, steel under the hinge at X 786.5 and 769. Pin line unchanged: X 755, Y 846. New part door_hinge_clamp_plates.
- Post halves: plate 65 to 70 mm tall with a tongue 32 to 40 mm, from two photos of an open door.
- Wiring enters through a rectangular opening 21 x 45 mm at X 743 to 764, Z 463 to 508 (was a round hole at Z 505).
- Front wall at Y 889 to 893. Lower wall foot at Z 322, edge radius 25 (was a sharp edge). Drain pockets at Y 1060, 1322, 1590. Lower wall holes: 22 mm at Y 1105 and 1518, 11.6 mm with collar at Y 1752. Rear drain slot Y 1800 to 1813.
- Behind the inner handle the steel is closed except for a slot 55 x 26 mm (Y 1412 to 1467, Z 604 to 630) and three small openings. The insulation keeps its cutout for the handle.
- The four airbag clip nuts sit on the recess, 11.5 mm further outboard than before; brackets and bolts follow.
- Colours: steel, hinges, nuts and post halves are body yellow. New: door_check_cover.
- The STEP of door_loom_boot is sound now.

## Fits, draft 1.5
- Opens freely to 48 degrees in the model; skin and post hinge touch at 55, skin and fender at 62. The real limit is unknown.
- Side airbag case (car model): 6.8 cc into the steel, not settled. Upper door card into the sealing bead 1.2 cc, both soft. Everything else under 0.9 cc, against interior 11.5.

## Open after draft 1.5
- The outer skin's lower corners stand 3 to 9 mm outside the photographed edge (car model's part).
- Upper hinge: the close-up puts it up to 5 mm lower and further inboard, but it lies at the edge of that picture.
- Upper edge of the large opening is up to about 1 cm off near Y 1290.

## New in draft 1.3: the steel leans, and most parts moved
Drafts 1 to 1.2 had the inner steel upright at X 691. Readings of one photo had been entered at the wrong scale. Replace the whole set, not single parts.
- Raised inner face leans inward toward the top: X = 675 - 0.054 x (Z - 400), so 675 at Z 400, 666 at Z 560, 659 at Z 700. The recess is 18 further outboard. Clips, loom, airbag nuts and brackets, sealing bead and insulation lean with it.
- Latch opening: Y 1865 to 1890, Z 543 to 575. The latch moved 70 inboard and 12 down from draft 1.2, to meet the striker pin at X 688 to 698, Z 552 to 560.
- Drain pockets at Y 1070, 1333, 1595. The triangular pressing lies at the level of the raised face.
- Lower hinge plate 12 further outboard than the upper one; nuts on Y 873 (lower) and 879 (upper); centers Z 423 and 678. Pin line unchanged: X 755, Y 846.
- (older) Check strap Z 634, pin X 746, Y 816 (unchanged). Lifter 24 inboard.
- Lower wall raised to Z 327 where it passes over the sill tread.
- Handle frame solved at Y 1363 to 1464, Z 617 to 686, X 672 to 683, each about 1 cm. The interior model's three-photo solve gives Y 1340 to 1447: not settled.

## New in draft 1.4: depth agreed with the car model and the interior
The figures for X in the draft 1.3 list above are 16 mm too small for the inner steel; these replace them. Replace the whole set.
- Raised face: X = 691 - 0.054 x (Z - 400) for Y up to 1700, then easing 12 mm further inboard by Y 1890. Recess 18 further outboard. Clips, loom, airbag nuts and brackets, sealing bead, insulation, lifter and lock motor moved out with it. One number sets it: OUTB in source/geo.py.
- Why: the four door photos fit almost equally well from X 675 to 692 (source/ba8.py). BMW's hip room (54.1 in, card to card) asks for about 692 to 700; the striker and body seal in the car model's photos ask for about 683. 691 is a middle, give or take 8 mm.
- Latch unchanged from draft 1.3, around the striker pin at X 688 to 698, Z 552 to 560.
- Handle opening 17 further forward and 7 higher, for a frame at Y 1345 to 1449, Z 623 to 695. The handle hangs loose in the black door's photo, so that photo no longer counts for it.

## Fits, draft 1.4 (older)
- Opens freely to 48 degrees with the check strap; skin, fender and post hinge half touch at 62. The post hinge half is a guess, so the real limit is unknown.
- Clear of the sill tread and its insert, closed and through the swing.
- Every part behind the steel is at least 3 mm outboard of the raised face.
- Checked against the car model's and interior's older parts: door card 8.7 cc, side airbag case 7.9, insulation against the old wiring 4.9, map pocket 1.8, rear corner cap 0.84. Interior 11.5 has since followed: only soft parts and the airbag brackets still touch, each under 1 cc. Skin 0.93, others in the door under 0.9.
- Gap to the body seal along the rear edge: the face is 9 to 16 mm outboard of the line the car model asked for. No extra lip was drawn, because no photo shows one.
- Striker, gasket and lock plate here are approximate; the car model's own are better.
- Not checked, open meshes: outer window strip, front hinge post, windshield pillar trim, rear pillar trim.

## Drafts 1.1 and 1.2: clip holes
- Seven holes for the door card's clips, Y/Z: 924/554, 937/412, 1324/402, 1477/402, 1620/404, 1792/540, 1849/699. The three along the lower edge were missing in draft 1. The same places are in ../interior from draft 11.4.
- They are the middle between two readings: the black door's photo put the lower and rear ones 6 to 9 mm higher, the interior model's camera and BMW's picture 6 to 9 mm lower. Nothing shows which is right, so heights here are good to about 1 cm.
- A second hole beside the third lower one, at 1599/407, is in the photo too. Its use is not known.

## Open
- Hidden and assumed: post hinge halves, roller box, lifter motor, toothed sector, front end of the beam, glass rail, second arm's guide.
- Second loom branch behind the lower edge of the big opening is not drawn.
- Glass inside the door above Z 772 is not drawn here; the inner steel ends there.
