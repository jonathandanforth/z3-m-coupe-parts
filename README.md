# Z3 / M Coupe parts

3D-printable replacement parts for the BMW Z3 and M Coupe. Not affiliated with or endorsed by BMW.

| Part | Revision | Status |
|---|---|---|
| [Console lid](console-lid/) | 0.8.0 | Satin surface by default, not printed yet. 0.5.0 is printed and in use in a car. |

## Layout

Each part has its own folder:

- `source/`: editable model files (Partdown, from Claude's 3D Builds)
- `cad/`: STEP and STL for any other CAD tool
- `print/`: 3MF files with print settings, for Bambu Studio
- `reference/`: photos and scans the part was measured from
- `CHANGELOG.md`: what changed in each revision

Parts that have not been started yet have the same folders, empty, and a README with the BMW numbers, the sizes to measure and the install order. See the [parts catalog](catalog/) for the full list.

## Revisions

Each part is versioned on its own, and releases are tagged like `console-lid-v0.4.0`.

- **Patch:** cosmetic or documentation change
- **Minor:** shape or strength change that still fits the same car parts
- **Major:** changes what it fits. 1.0.0 is the first revision proven in a car.

These are hobby designs. Check fit and strength yourself before relying on one.

## License

[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Use, change and share these for non-commercial purposes, with credit to [jonathandanforth](https://github.com/jonathandanforth). Full terms are in [LICENSE](LICENSE).

Exception: the [antenna plug STL](antenna-plug/print/LICENSE.md) is made from someone else's design and stays under CC BY-NC-SA 4.0.
