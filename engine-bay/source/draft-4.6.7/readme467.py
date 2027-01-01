D='engine-bay/';s=open(D+'README.md').read();assert '# M Coupe engine bay, draft 4.6.6' in s
def r(a,b):
    global s;assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
r('# M Coupe engine bay, draft 4.6.6\n','# M Coupe engine bay, draft 4.6.7\n')
new='''## What changed in 4.6.7

**The firewall is redrawn as one clean sheet, and the steering column now has its hole where the column really runs.** 22 parts changed: the firewall, 13 clips and plug holders, the sound mat, four seals, pads and trims on its edge, the strut in front of it, the control loom and the cable of the heater valve (`changed-in-4.6.7.csv`). The replaced files are in `old-draft-4.6.6/`. Picture: `pictures/firewall-4.6.6-to-4.6.7.png`.

What was wrong: the column's hole had only been placed by eye. No scan and no photo shows that spot. The stretch of draft 4.6 then moved it up by about 15 mm and made it oval, like all the other round holes in the sheet. The interior's older column had been turned onto this hole, so the two seemed to agree. The sheet also had ragged cuts where clips and the cowl cover ran into it.

| Part | Place and size in 4.6.7 (master heights; 10 more in this folder) | How it is known | Error |
|---|---|---|---|
| Line of the steering column | through X 305.5, Y 610, Z 552, direction (0.049, 0.937, 0.347) | interior draft 13.11: measured from the steering wheel in five photos | 15 mm sideways |
| Hole for the column | 58 mm, center of the seat at X 305, Y 594, Z 546 | on that line; the size fits the lower bearing of the interior | size estimated |
| Seat around it | flat, 94 mm wide, square to the column | estimated: the flange of the lower bearing has to lie flat | not known |
| Three screw holes | 6.6 mm, on a circle of 78 mm | from the interior's bearing | not known |
| Hole for the gas pedal cable | 14.6 mm at X 258, Z 575 | from the interior's cable bush | not known |
| Surface, outline, beads, other openings | within 0.1 mm of 4.6.6 outside the seats | as before | as before |
| Top edge | up to 21 mm lower at the outer ends, so it stays under the cowl cover | the cowl cover | estimated |
| Clips and plug holders | 1 to 4 mm further forward, so the base lies on the sheet and only the shank goes through; three moved up 8 to 13 mm, clear of an opening or a hose | which clip sits where is a guess, as before | not known |

Checked: one closed body, 2.4 mm thick. The interior's column tube, lower bearing and inner shaft pass without touching it; in 4.6.6 the bearing and the shaft cut into it. All 22 parts were tested against every other part here.

Still open: the lower edge of the seat reaches back to Y 614, and the driver's floor carpet and foot rest already ran into the old sheet and still do. The steering shaft of interior 13.11 passes the left engine mount arm about 8 mm too low (at Y 41 to 108).

'''
r('## What changed in 4.6.6\n\n',new+'## What changed in 4.6.6\n\n')
open(D+'README.md','w').write(s)
