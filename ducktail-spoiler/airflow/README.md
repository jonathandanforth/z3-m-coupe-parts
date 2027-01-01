# Ducktail airflow simulation

Steady airflow around three full-size M Coupe bodies: no spoiler, plain ducktail, wiper cutout ducktail. Results are in `results.md`.

## Setup, the same for all three
| Item | Value |
|---|---|
| Solver | OpenFOAM v2412, simpleFoam (steady, incompressible) |
| Speed | 70 mph (31.29 m/s), no wind |
| Ground and wheels | Road moves at 70 mph and the wheels turn |
| Car | Left half with a mirror plane down the middle. The bodies are symmetric. Forces are doubled |
| Tunnel | 6.4 m wide (half), 6.4 m high, 9.6 m ahead and 20.8 m behind the front axle |
| Main mesh | About 880,000 cells: 6 mm at the spoiler, 12 mm at the tail, 12 to 25 mm on the car |
| Coarser mesh | About 510,000 cells, every size 25% larger |
| Turbulence models | k-omega SST (main), realizable k-epsilon (check) |
| Floor height | 5 mm above the tyre contact line, so the tyre edge can be meshed |
| Forces | Area 1.77 m2, air 1.2 kg/m3. Front and rear lift are split at the axles |

## Run it again on a new body
1. Install the solver: `micromamba create -p /opt/of -c conda-forge openfoam=2412`, and `pip install numpy scipy trimesh pyvista matplotlib`.
2. Copy `scripts/` to a local disk and put the five STL files from [`m-coupe-master/airflow/`](../../m-coupe-master/airflow/) in a `car/` folder beside the scripts.
3. For each body (`bare`, `plain`, `wiper`), run `. ./of.sh`, then
   `python3 windtunnel.py prep c_bare bare 0.4`, `python3 windtunnel.py mesh c_bare`, `AVG_FROM=1000 python3 windtunnel.py solve c_bare 2000`.
   Use 0.5 instead of 0.4 for the coarser mesh, and add `realizableKE` to `prep` for the second model.
4. `python3 compare.py c 1000` prints the differences. `chart.py` and `pictures.py` draw the images.

One body takes about 9 minutes to mesh and 3 hours to solve on one core. Three run side by side on four cores.
The body files must keep their names, axes and millimetre scale.
