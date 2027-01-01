# Ducktail airflow results, 24 December 2026

At 70 mph the simulation finds no dependable change in drag or lift from either ducktail. The wiper cutout makes no dependable difference either.

Air leaves the car at the back edge of the roof in all three versions. The ducktail sits below that, in the slow swirling air behind the glass, so little fast air reaches it.

## Change from no spoiler, pounds at 70 mph
Minus means less drag or less lift. Total drag in the runs was about 80 to 95 lb.

| Test | Version | Drag | Front lift | Rear lift |
|---|---|---|---|---|
| Main mesh | Plain | -2.6 | +0.5 | -7.0 |
| Main mesh | Wiper cutout | -1.8 | 0.0 | -5.3 |
| Coarser mesh | Plain | +0.9 | +0.4 | +3.4 |
| Coarser mesh | Wiper cutout | +0.9 | +0.4 | +2.2 |
| Second turbulence model | Plain | +0.7 | +0.7 | +0.1 |
| Second turbulence model | Wiper cutout | +0.7 | +0.4 | +0.1 |

The rear lift change flips sign between the tests, so its direction is not established. The two ducktails differ from each other by 2 lb of rear lift or less, and that flips sign too.

## Limits
- The solver looks for a steady flow, but the air behind this car keeps moving. The no spoiler run on the main mesh wandered most. Steady solvers are known to be weak in this kind of wake.
- The underbody is flat and no air passes through the nose, so total drag and lift are not real-car figures.
- The front of the car and the underbody are estimates. The rear is fitted to the scan.
- Only two mesh sizes were run, and the finer one is not shown to be fine enough.
- The coarser wiper cutout run was averaged over 650 steps and the other two coarser runs over 800.
- A time-resolved simulation of the whole car would be the next step up. It needs far more computing than this four-core machine.

The body files used were saved about 23:50 UTC on 23 December. Their fingerprints are in `car-files-used.sha256`.
