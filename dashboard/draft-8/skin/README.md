# Dashboard draft 8: clean skin

33 parts in `stl/`, all closed meshes, listed in `parts.csv`, in the car's shared axes (mm; zero on the ground, centerline, under the front axle; +Y rearward, +Z up, +X the car's left).

- Replaces the skin parts of draft 7.2 that have the same names (there with `dash_` in front where that existed). `dash_cover_corner` is dropped: its shape is now part of the passenger cover.
- Drawn as smooth surfaces fitted to photos with matched cameras; no scan bumps.
- Accuracy: edges about 5 to 10 mm. No ruler has been on this dash yet.
- The air bag lid is an outside shape only, for looks.
- `step/` holds a solid of most parts, made of flat facets (0.06 mm from the mesh, 0.25 mm for the driver and passenger covers). Left out here because of their size, use the STL: airbag_lid, dash_body, dash_lower_end, dash_lower_end_outer, driver_cover, front_panel, instrument_tunnel, passenger_cover, window_duct_left, window_duct_right. Left out here because of their size, use the STL: airbag_lid, dash_body, dash_lower_end, dash_lower_end_outer, driver_cover, front_panel, instrument_tunnel, passenger_cover, window_duct_left, window_duct_right. No 3MF files: the owner has not asked for them.
- Cleared against the car body on 1 January 2027: front_panel (wiper motor foot), driver_cover (windshield pillar trim, knee panel), passenger_cover, dash_lower_end, dash_lower_end_outer. door_post_strip moved to the steel folder, redrawn; glove_box to the glove box folder.
- Fitted to center console draft 13 on 1 January 2027 (gauge panel, bolsters, felt, console shell): passenger_cover, driver_cover, dash_lower_end, clip_legs, clip_sockets, spring_nuts, radio_frame. The radio frame is 12 mm narrower than before, because the new panel's opening is; its width is taken from the panel, not measured.
- passenger_cover: the edge beside the gauge panel was redrawn as one smooth line, checked on two photos.
- Printed text and makers' lettering are left out: labels are blank.
