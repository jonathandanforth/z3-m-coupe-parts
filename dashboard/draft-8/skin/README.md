# Dashboard draft 8: clean skin

56 parts in `stl/`, all closed meshes, listed in `parts.csv`, in the car's shared axes (mm; zero on the ground, centerline, under the front axle; +Y rearward, +Z up, +X the car's left).

- Redrawn on 1 January 2027 (fifth stage) from nine open-door photos of a stock 1999 M Coupe with matched cameras. The photos belong to someone else and are not in this folder.
- Replaces the parts of draft 7.2 with the same names (there with `dash_` in front where that existed), and its `vent_wheels`, `vent_marks`, `vent_tabs`.
- Smooth surfaces through measured lines; no scan bumps.
- Accuracy: visible edges about 2 to 5 mm. Hidden parts are marked estimated in `parts.csv`. No ruler has been on this dash yet.
- The airbag lid, box and brackets are outside shapes only, for looks.
- `step/` holds a solid of most parts, made of flat facets (0.06 to 0.35 mm from the mesh; the STL files are finer).
- Left out here because of their size, use the STL: airbag_lid, dash_body, dash_lower_end, dash_lower_end_outer, driver_cover, front_panel, instrument_tunnel, passenger_cover, side_vent_left, side_vent_right, window_duct_left, window_duct_right. Left out here because of their size, use the STL: airbag_lid, dash_body, dash_lower_end, dash_lower_end_outer, driver_cover, front_panel, instrument_tunnel, passenger_cover, side_vent_left, side_vent_right, window_duct_left, window_duct_right. No 3MF files: the owner has not asked for them.
- Left and right vents and outlets are not mirror images of each other. That is how the photos show them.
- Printed text and makers' lettering are left out: labels are blank.
- [step-true-shape](step-true-shape/) holds the center vent as nine exact solids at its real height in the car. `stl/` and `step/` keep the lower height of all other dash parts: see [cabin height](../../../m-coupe-master/stage-2027-01-01-cabin-height/). What sits behind the vent's blades is assumed.
