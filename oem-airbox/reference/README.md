# Reference material

What the original airbox is being modeled from: a 1999 M Coupe with the US S52 engine.

- `bay/`: the empty airbox space, with a tape measure (cm)
- `calipers/`: MAF inlet and the rubber mounting dome
- `stock-airbox/`: the original box, its inner inlet tube, flared outlet and mounting post
- `scan/stock-airbox-scan.glb`: phone scan (Scaniverse) of the stock box on a bench, in meters, Y up
- `scan/stock-airbox-isolated-mm.stl`: the box cut out of that scan, in mm. It has holes underneath and inside.
- `scan/engine-bay-scan.glb`: phone scan of the empty bay, in meters, Y up. The hood was not scanned.
- `processing/`: the scripts that isolated and aligned the scans, kept as a record. They use fixed paths and intermediate files that are not included, so they won't run as they are. `stock-box-over-photos.jpg` shows the stock scan placed in the bay photos.

Sizes are listed in [measurements.md](measurements.md).

The scans make thin edges look 2 to 3 mm too thick. Overall scale seems right to 1-2%. Use calipers for anything that seals or clamps.
