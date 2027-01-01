# Window switch brace

Repairs for a [shifter surround](../shifter-surround/) whose window switches (61318368941) push right through. They keep the original trim. For a whole new trim, see [shifter-trim](../shifter-trim/).

**Status:** **do not print any brace in this folder for a car.** With the console frame in place, the 0.9.3 braces hit its front ledge and rear wall. Older ones, 0.7 included, have the same problem. Version 0.9.4 is drawn to clear both but has not been printed, glued or tested for strength, so only its source is here.

| Version | State | Files |
|---|---|---|
| Setting tool and switch test piece | Printed. A real switch clicked into the test piece well. The tool only went in with much force: its ribs are too big | `cad/*/setting-tool-0.9.1`, `cad/*/switch-test-piece-0.9.1` |
| Brace 0.9.3, four versions a side | Don't print, hits the console frame | `cad/*/brace-0.9.3-*` |
| Brace 0.9.4 | Drawn for a console that is out of the car. Room by computer: 0.8 mm to the ledge, 1.2 mm to the frame wall, from sizes good to 1 to 2 mm | `source/brace-0.9.4/` |
| Hanger from above 0.3 | Not printed. Needs both factory ledges cut off, which can't be undone, and depends on glue | `from-above/` |

## Sizes that are measured

Window switch, by caliper: cap 18.5 x 35.9 to 36 x 6 mm. Body below the lip 34.8 x 18.84. Bottom of the base to the top of the lip 14.9. Socket 5.5 below the base. The bottom of the base sits 24.63 mm below the cap's edge.

Around the switch hole, from photos of a console out of the car, 1 to 2 mm, counted from the middle of the switch: frame ledge from 22 to 24.5 mm in front, about 15 mm below the top of the trim. Frame wall 24 to 25.5 mm behind. On both sides a steel bracket's screw head sits toward the door.

## What was learned

- Many trims have torn factory walls, so a brace must not take its place from them.
- Check every tool and jig against its neighbors in the car. Only 23 to 24 mm are free between the shifter ring and the padded rail.
- Glue is the weak point. A push of 100 N on one end put up to 6 MPa on the glue of brace 0.9.1, about what glue makers give for ABS at room temperature. Spreading the glue under the trim brought that down to 2.4. These are computer estimates.

ASA, solid, inner side down, no supports. The scripts in `source/` are a record and need their paths edited.
