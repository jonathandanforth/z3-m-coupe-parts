# Z3 / M Coupe parts

3D-printable replacement parts for the BMW Z3 and M Coupe. Not affiliated with or endorsed by BMW.

![Console lid, four views](console-lid/images/overview.png)

## Printed and in use

| Part | Version | What has been proven |
|---|---|---|
| [Console lid](console-lid/) | 0.5.0 | **Printed in ASA, fitted and in use in the car.** A printed frame first confirmed the length, hinge, rings and latch. It has faint lines about halfway up and a rough latch tip. |
| [Antenna hole plug](antenna-plug/) | | **Printed and on the car,** in yellow PLA. The next one should be ASA. |
| [Speaker adapter](speaker-adapter/) | | **Made, and it worked.** Which of the three files were printed is not recorded. |

The console lid's newest version, [0.8.0](console-lid/), has the same size, hinge and latch as 0.5.0, a satin surface and a redrawn inside. **It has not been printed yet.** Two trial versions between them, with a fine grain and a leather texture, were also printed in ASA. The leather one came out well overall, but both had a line about 40 mm up, and 0.8.0 may have it too.

## Drafts

Everything in this table is unmeasured or only partly measured, and almost none of it has been printed or fitted. Sizes come from photos and phone scans. Check them on your car first.

| Design | Covers |
|---|---|
| [Master model](m-coupe-master/) | the whole stock car, 2,609 parts, in shared axes |
| [Interior](interior/) | 411 parts: console, seats, door trim, wheel, carpets, headliner. [The center console](interior/draft-13/) is new, measured out of the car |
| [Dashboard](dashboard/) | 150 parts, front, back and behind. New skin, and what is behind it: [draft 8](dashboard/draft-8/) |
| [Engine bay](engine-bay/) | 845 parts, with the stock or the growl airbox and the inside of the engine |
| [Underbody and wheels](underbody/) | 296 parts, for display, with a printable 1:5 wheel set |
| [Lights](lights/) | 177 parts, all six kinds of lamp, inside and out |
| [Inside of the doors](door-inside/) | 58 parts: steel, hinges, latch, window lifter, wiring |
| [Ducktail spoiler](ducktail-spoiler/) | plain, and with a rear wiper cutout |
| [Front mud flaps](mud-flaps-front/) | one piece a side |
| [Rear mud flaps](mud-flaps-rear/) | curved and flat versions |
| [Trim parts](trim-parts/) | 106 parts: cargo area and tailgate, tire repair kit, tools for show, clips, caps, column covers, cabin air outlet, sill strip and more |
| [Shifter surround](shifter-surround/) | the trim around the shifter and window switches |
| [Shifter and switch trim, one piece](shifter-trim/) | custom replacement that carries the window switches |
| [Window switch brace](window-switch-brace/) | custom repairs for switches that push through. Brace 0.9.4 is ready for a dry fit, not for glue |
| [Armrest with cupholder](armrest/) | custom, concept |
| [Door handle repair bracket](door-handle-bracket/) | custom |
| [Loose hardware](loose-hardware/) | 15 screws, clips, nuts and caps, for the car model |
| [Cargo cover roller case](cargo-cover-case/) | the case behind the seats, with its end covers |
| [Cargo cover holder](cargo-cover-holder/) | the hooks near the hatch |

### On other branches

| Design | What it is | Status |
|---|---|---|
| [Heater control lever](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/climate-lever/heater-control-lever) | lever with a steel pin instead of the plastic one that snaps | Not printed. Sizes from one photo, and some are known to be wrong |
| [Growl air box](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/growl-airbox/growl-airbox) | custom, louder | Not printed, paused |
| [Stock air box copy](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/oem-airbox/oem-airbox) | copy of the original | Not printed, not a drop-in yet |
| [Trim clip 51138399231](trim-clips/) | one of eleven clips | No record of a print |

## Research and tools

| Folder | What it is |
|---|---|
| [Overlay check](overlay-check/) | every mismatch found by laying the model over photos and scans |
| [Printing lessons](printing-lessons/LESSONS.md) | what test prints in ASA taught, and how sure each lesson is |
| [Texture library](texture-library/) | textures to put on any curved part, with a script |
| [Texture tiles](texture-tiles/) | 13 flat sample tiles with their settings |

## Layout

Each part has its own folder:

- `source/`: editable model files (Partdown, from Claude's 3D Builds)
- `cad/`: STEP and STL for any other CAD tool
- `print/`: 3MF files with print settings, for Bambu Studio
- `reference/`: photos and scans the part was measured from
- `CHANGELOG.md`: what changed in each revision

Phone scans of the car itself are in [`scans/`](scans/).

Parts that have not been started yet have the same folders, empty, and a README with the BMW numbers, the sizes to measure and the install order. See the [parts catalog](catalog/) for the full list.

## Badges and names

BMW's roundels, M badges, model lettering, tire lettering and label texts are left out of the models and pictures. Blank badges and plates mark their places. BMW, M and Z3 are trademarks of BMW AG, used here only to say which car a part fits. Other people's photos are linked, not copied.

## Revisions

Each part is versioned on its own, and releases are tagged like `console-lid-v0.4.0`.

- **Patch:** cosmetic or documentation change
- **Minor:** shape or strength change that still fits the same car parts
- **Major:** changes what it fits. 1.0.0 is the first revision proven in a car.

These are hobby designs. Check fit and strength yourself before relying on one.

## Contributing

Help is welcome, with or without Claude. A ruler photo or a "printed it, fits" report counts as much as a model.

- [CONTRIBUTING.md](CONTRIBUTING.md): where help is most useful, how to get only the files you need, what must stay out, and how to send a pull request
- [CLAUDE.md](CLAUDE.md): the short instructions that Claude Code reads on its own
- Guides: [finding sizes](guide/measuring.md), [known sizes of the car](guide/reference-sizes.md), [modeling](guide/modeling.md), [printing](guide/printing.md)
- [tools/](tools/): checks for printability, for matching a photo's camera, and for private details

## License

[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Use, change and share these for non-commercial purposes, with credit to [jonathandanforth](https://github.com/jonathandanforth). Full terms are in [LICENSE](LICENSE).

Exception: the [antenna plug STL](antenna-plug/print/LICENSE.md) is made from someone else's design and stays under CC BY-NC-SA 4.0.
