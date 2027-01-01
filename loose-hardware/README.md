# Loose hardware: 38 loose screws, clips and caps, modeled

**Status:** draft 1, 1 January 2027, **measured from photos, not with calipers.** Nothing was printed or test fitted.

![The pieces, numbered](images/labeled-photo.jpg)

Fourteen kinds, 15 parts (the expanding rivet is two). Numbers match the photo. (Its label for no. 10 is out of date: see the corrections below.)

- `cad/step/`, `cad/stl/`: one file per part, mm. Axis on Z, head up, underside of the head or washer at Z 0. All are valid and closed. Screws with a loose washer and the locknut with its ring hold two solids.
- `parts.csv`: number found, BMW number, place, which existing part each one should replace, what is measured and what is guessed.
- `images/overlays/`: photo, outline (green traced from the photo, red the model), model in the same view.
- `source/`: `parts.py` builds the parts (build123d), `cam.py` and `fit2.py` match the camera and lay the models over the photos.

## How they were measured
Both photos show the printed grid sheet. The camera was solved from the sheet's corner markers, and each model was turned to its pose in the photo. No caliper was used, and nothing was test fitted. Most sizes should be within about 0.5 mm; the short bolt (12) and the spring clip (4) within about 1 mm.

| No. | Found | Part | BMW number | Sure? | Main sizes (mm) | Guessed |
|---|---|---|---|---|---|---|
| 1 | 5 | slotted locking knob | 51468401895 | likely | head 18.4 x 3.2, 24.2 long | slot depth |
| 2 | 7 (5 with screw) | expanding rivet, sleeve and screw | 51488353567 | sure | flange 11.7, sleeve 12.4 long, screw 12.6, head 8.2 | inside of the sleeve, cross recess |
| 3 | 1 | storage box cap | 51468401861, molded 8 401 812 | likely | 26.3 across, recess 18 | thickness; both tabs are broken off and not drawn |
| 4 | 1 | roller case spring clip | 51478410040 | likely | 9.9 wide, 13.5 x 14.6 | the leaf behind the hook |
| 5 | 3 | M6 nut with plate | 07129904553 or 07129905542 | type sure, place likely | plate 17.7, hex 10 | height |
| 6 | 3 | gold screw with washer | 07119906765 | likely | ST4.8 x 19, head 9.7, washer 11.9 | recess |
| 7 | 1 | sheet metal nut | 07129904150 | likely | 16.8 x 10.9 x 5.6 | inside of the thread; whether its collar stands out or in |
| 8 | 1 | grained screw cap | 51161949793 | likely | 11.7 x 5.5 | underside; the grain is not drawn |
| 9 | 1 | black screw with small washer | 51181835719 | probable | ST4.8 x 20, head 9.0 | recess |
| 10 | 1 | black hex screw with large washer | 07147129161 or 07119916949 | guess | ST4.8 x 20, washer 14.4 | hex 8 |
| 11 | 3 | M6 locknut with nylon ring | | place unknown | hex 10, 8.3 high | ring |
| 12 | 1 | short bolt with washer | | place unknown | M5 x 10.5, hex 8, washer 11.3 | length (out of focus) |
| 13 | 1 | blunt gold screw with washer | | place unknown | 3.2 x 11.3, head 7.1 | recess |
| 14 | 4 | tiny black screw for plastic | | place unknown | 2.6 x 7.9, head 5.5 | recess |

## Corrected since 2026-12-30
- No. 10 has a hex head, so it is not the front bumper trim screw (07119907988) named before. Hex screws of this size hold the air ducts, the lower covering and the wheel arch trim.
- No. 12 is M5, not M6.
- No. 7 is 16.8 mm long, not 19.

## Already in the car model: replace, don't add
Five kinds were drawn earlier with estimated sizes.

| This part | Replaces | Difference |
|---|---|---|
| loose_slotted_knob | trim_floor_mat_lock_button, cargo_tool_flap_knobs | real shape; the "Cargo flap knob" print model was made from the same photos, compare the two |
| loose_push_rivet_sleeve, _screw | trim_cover_rivets | real shape |
| loose_storage_box_cap | trim_storage_box_caps | 26.3 mm, not 23 |
| loose_grained_screw_cap | trim_tailgate_screw_caps, trim_console_screw_caps, dash_trim_screw_caps | 11.7 mm, not 14 |
| loose_roller_cover_clip | cargo_cover_case_clips | bent shape from the real clip |

Not drawn: the scrap of black plastic stuck in the clip, rust, and broken edges. These are for the reference model, not for making load-bearing fasteners.
Part lists and drawings: bmwpartsdeal.com, 1999 M Coupe, vehicle_trim pages stowage_box, lateral_trim_panel, trunk_trim_panel, roller_screen_load_area_roller_net.
