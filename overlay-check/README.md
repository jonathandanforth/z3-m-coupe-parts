# Overlay check

The car model was laid over photos and phone scans, each photo with a camera solved from points whose place is known independently. Every mismatch is a row here, with its size, what the new size was worked out from, and whether it is fixed or open.

The pictures themselves are left out: they show other people's photos or private ones. Sale listings and BMW pictures are named or linked only.

| Table | Rows |
|---|---|
| [dashboard.csv](views/dashboard.csv) | 56 |
| [doors.csv](views/doors.csv) | 52 |
| [engine-bay.csv](views/engine-bay.csv) | 125 |
| [interior.csv](views/interior.csv) | 62 |
| [lights.csv](views/lights.csv) | 35 |
| [outside.csv](views/outside.csv) | 72 |
| [tonneau.csv](views/tonneau.csv) | 25 |
| [trim.csv](views/trim.csv) | 44 |
| [underbody.csv](views/underbody.csv) | 85 |

[outside-edges.csv](measurements/outside-edges.csv) holds 368 measured points on the edges of the hood, doors, side panels and wheel arches.

| Column | What goes in |
|---|---|
| area | outside, engine bay, interior, dashboard, doors, lights, underbody, trim |
| view | short plain name, for example "rear bumper, from behind, loose" |
| source | whose photo or scan: this car, restoration photo, listing (link only), BMW picture (link only), scan and date |
| camera_match | how the camera was solved, with which known points |
| camera_error | typical distance between the known points in the photo and in the model, in mm on the car and in pixels |
| part | the part a mismatch is about (one line per part with a mismatch, repeat the view; one line with "all" when nothing is off) |
| size | what is too large, small or out of place, in mm and in the car's axes (X left, Y rearward, Z up), or "ok" |
| proportions | shape against its own parts and neighbors: angles, radii, ratios, gaps, counts of ribs or bolts, or "ok" |
| finish | color, gloss, texture, transparency, visible facets or waves, or "ok" |
| sized_from | the known measurement or neighbor the new size comes from |
| scan_says | what the LiDAR scan shows at that place, or "not scanned" |
| status | fixed, open, or photo car differs |
| model_part | file name in the car model |


## How it was done

- The camera is solved from known points, never from the part being checked. A few known points are left out of the fit and their error is reported.
- Where photo and scan disagree by more than the camera error, both are written down. A sensible pressed shape beats a bump in a scan.
- Colors in photos shift with the light, so a part is compared with its neighbors in the same photo.
