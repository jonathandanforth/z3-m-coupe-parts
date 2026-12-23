# Z3 / M Coupe parts

3D-printable replacement parts for the BMW Z3 and M Coupe. Not affiliated with or endorsed by BMW.

| Part | Revision | Status |
|---|---|---|
| [Console lid](console-lid/) | 0.4.0 | Fit checked with a printed test frame. This revision has not been printed yet. |
| [Original airbox](oem-airbox/) | 0.1.0 | In progress. Modeled from a scan, with some parts guessed. Nothing printed yet. |

## Layout

Each part has its own folder:

- `source/`: editable model files (Partdown, from Claude's 3D Builds)
- `cad/`: STEP and STL for any other CAD tool
- `print/`: 3MF files with print settings, for Bambu Studio
- `reference/`: photos and scans the part was measured from
- `CHANGELOG.md`: what changed in each revision

## Revisions

Each part is versioned on its own, and releases are tagged like `console-lid-v0.4.0`.

- **Patch:** cosmetic or documentation change
- **Minor:** shape or strength change that still fits the same car parts
- **Major:** changes what it fits. 1.0.0 is the first revision proven in a car.

These are hobby designs. Check fit and strength yourself before relying on one.

## License

[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Use, change and share these for non-commercial purposes, with credit to [jonathandanforth](https://github.com/jonathandanforth). Full terms are in [LICENSE](LICENSE).
