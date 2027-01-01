# M Coupe master model

The whole car without any optional design: body, glass, lights, cabin, engine bay, underbody and wheels. Every part can be placed and checked against its neighbors. STEP AP214, full size.

**Status:** draft from 30 December 2026, **mostly not measured.** Do not print from it to fit a car without checking the sizes first.

![Front](images/front.jpg)
![Rear](images/rear.jpg)
![Side](images/side.jpg)
![Engine bay](images/engine-bay.jpg)
![Tailgate open](images/tailgate-open.jpg)

The pictures are from 28 December 2026 and older than the files. Badges are painted over.

| File | What is in it |
|---|---|
| cad/m-coupe-stock-body-and-glass.zip | Body shell and the steel under it, panels, doors, tailgate inside and out, glass |
| cad/m-coupe-stock-outside-details-and-lights.zip | Lights, trim, clips, caps, hood with hinges and locks, insides of the doors, sunroof, window seals, accessories |
| cad/m-coupe-stock-dashboard-and-console.zip | Dashboard, vents and center console |
| cad/m-coupe-stock-cabin-and-cargo.zip | Seats, door trim, steering, pedals, lining, cargo area |
| cad/m-coupe-stock-engine.zip | The engine inside and out, air intake, charging and belts |
| cad/m-coupe-stock-engine-bay.zip | The rest of the engine bay in nine files by area. The wiring file takes a few minutes to open |
| cad/m-coupe-stock-underbody-and-wheels.zip | Suspension, brakes, wheels, driveline, exhaust, fuel system |
| [stage-2027-01-01](stage-2027-01-01/) | **Newer:** 81 parts of the tailgate, cargo area, rear corner, door opening and floor, STL. They replace the parts of the same name in the zip files |
| [stage-2027-01-01-front-and-arches](stage-2027-01-01-front-and-arches/) | **Newer:** 41 parts: hood, bumpers, fender sides, doors, quarters and wheel arches, STL |
| [stage-2027-01-01-tunnel-and-gills](stage-2027-01-01-tunnel-and-gills/) | **Newer:** 41 parts: side vents, wipers, cowl, tailgate opening and seal, small corrections, STL |
| [stage-2027-01-01-cabin-height](stage-2027-01-01-cabin-height/) | **Newer:** the cabin sits about 25 mm higher and the door panels further back. 5 large parts already moved, and a table with the shift of every other part, STL |
| [stage-2027-01-01-doors-and-gill-flank](stage-2027-01-01-doors-and-gill-flank/) | **Newer:** 25 parts: door seal and its corner, door post trim, door insides, hood and side panel around the side gill, floor and carpets, STL |
| [stage-2027-01-01-hood-hinge-and-side-walls](stage-2027-01-01-hood-hinge-and-side-walls/) | **Newer:** 60 parts: hood hinge and gas strut, steel around the strut towers, door hinges and insides, floor, carpets, mats and sill trim, STL |
| [stage-2027-01-01-tailgate-doorpost-cabin](stage-2027-01-01-tailgate-doorpost-cabin/) | **Newer:** 93 parts: tailgate sill trim and painted walls, door post with seal and striker, door insides, dashboard, seats, crossmember, engine mounts and floor, STL |
| [stage-2027-01-01-wheel-housings-firewall](stage-2027-01-01-wheel-housings-firewall/) | **Newest:** 136 parts: rear wheel housings with damper towers, soundproofing, firewall, dashboard, steering column and wheel, cargo trays, rear wiper strips, STL |
| part-list.csv | Every part: area, name, status, BMW numbers, where its shape comes from |

`part-list.csv` has 2,609 rows. The model holds about engine bay draft 4.3.1, interior draft 11.2, dashboard draft 5.5 and headlight draft 2. The folders [engine bay](../engine-bay/), [interior](../interior/), [dashboard](../dashboard/), [lights](../lights/) and [insides of the doors](../door-inside/) are newer than what is in these files.

BMW's roundels, M badges, model lettering, tire lettering and label texts are left out. Blank badges and plates mark their places.

 The custom designs are not in it. The [ducktails](../ducktail-spoiler/), [rear mud flaps](../mud-flaps-rear/), [armrest](../armrest/), [door handle brackets](../door-handle-bracket/), [window switch brace](../window-switch-brace/) and [growl airbox](../engine-bay/) have their own folders.

## Axes, shared by every part
Millimetres, full size. Zero is on the ground, on the centreline, under the front axle.
+Y runs to the rear, +Z up, +X to the car's left (US driver's side). The rear axle is at Y 2459.
Every file uses these axes, so they fall into place when opened together.

## How far to trust it
- This is an independent model made from phone scans, photos with rulers and BMW's published sizes. It is not BMW data.
- The outline seen from the side and the windows follow straight-on photos, within about 5 mm. The cabin's width follows photos and published sizes, to about 1 cm. Below the windows and at the rear the large shape follows a phone scan of the entire car, left and right averaged. The scan's own surface is lumpy, so waves shorter than about 280 mm were taken out and every panel is cut from one smooth surface.
- The body stands at this car's ride height, on coilovers. Panel gaps are BMW's own figures, 5 mm and 5.5 mm at the doors.
- Thicknesses and hidden faces are placeholders. The status column in part-list.csv says which parts are detailed and which are simple stand-ins that only mark the space.
- Measure the car before making anything that has to fit it. Have someone qualified check any part before it is used on the road.
- "Trunk pieces that are out of the car" and "accessories and other versions" are stock or period parts that this car does not have fitted.
- Two parts read back with a flaw in one face: the right side vent in "dashboard-and-vents.step" and the cover flange in "dashboard-covers.step". Everything else passes a solid check.
- New on 28 December: the inside of the engine, the steel under the skin, and the insides of the hood, doors, tailgate, lamps and mirrors. BMW publishes drawings for these but no sizes, so their thickness and exact place are fitted to the space between the outer panel and the trim, and the status column marks them approximate.
- The airbag units are plain outer shapes with nothing inside.
- The front mud flaps are the bought set that is on this car.

## cargo-mounting-points.csv
34 mounting points and 18 floor or wall points in the cargo area, in the car's axes, with a confidence for each. They come from nine photos of the car, solved together. Neighboring points are good to about 1 cm. The block as a whole is good to about 4 cm front to back and in height, and 2 to 3 cm sideways. The right wall's height is copied from the left.

## airflow/
| File | What it is |
|---|---|
| m-coupe-no-spoiler.stl | Closed body at ride height, with wheels, mirrors and exhaust tips |
| m-coupe-plain-ducktail.stl | The same body with the plain ducktail |
| m-coupe-wiper-cutout-ducktail.stl | The same body with the wiper-cutout ducktail |
| spoiler-only-*.stl | The spoiler alone, in the same position, for measuring its own force |

Each body is one closed solid. The saved files were read back and passed a watertight check. Tyres are cut flat at Z 0.
The front area is 1.79 m2. A published Z3 figure is 1.8 m2, and it was not used to make the shape.
These bodies are from 23 December and were kept because the [airflow simulation](../ducktail-spoiler/airflow/) used them. They are older than the car above.

## What the airflow runs can and cannot say
Comparing the three bodies with each other is the good use. Treat total drag and lift as rough, because the underbody is flat and no air passes through the nose.
