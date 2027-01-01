import csv
D='engine-bay/';s=open(D+'README.md').read();assert '# M Coupe engine bay, draft 4.6.4' in s
def r(a,b):
    global s;assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
r('# M Coupe engine bay, draft 4.6.4\n','# M Coupe engine bay, draft 4.6.5\n')
r('548 are modeled in detail, 317 are approximate.','551 are modeled in detail, 314 are approximate.')
new='''## What changed in 4.6.5

**Both engine mount arms are redrawn as the real castings, the mounts stand where the arms put them, and the washer hoses reach the nozzles on the hood.** 18 parts changed (`changed-in-4.6.5.csv`). The replaced files are in `old-draft-4.6.4/`.

- **`engine-mount-arm-left` (BMW 11811141137), `engine-mount-arm-right` (11811138249):** they were plain wedges. Now they are hollow castings with their flanges, tabs, pockets and openings.
- **`engine-mount` (11812283798):** redrawn after BMW's drawing, upright, center at X 262.8, Y 8.9 on both sides, rubber body Z 264 to 337. It used to lean, 5 mm further in and 23 mm further back. **The seat in the front axle carrier has to follow.**
- **`engine-mount-arm-bolts` (07119901314, M8 x 26), `engine-mount-nuts` (22116779973, M10), `engine-mount-heat-shield` (11811138228):** redrawn at the new places. The lower nut was missing, and the heat shield used to float.
- **`engine-block`:** eight tapped holes, and a flat seat with two pads for the right arm.
- **`washer-hose`, `washer-hose-tee`, `washer-valves`, `washer-hose-elbow-left`, `washer-hose-elbow-right`:** the hose used to end under the cowl cover. It now runs from the hood hinge on the right under the hood to both nozzles.
- **`right-harness` with straps and tag, `washer-hose-main`, `washer-hose-rear`:** lowered behind the strut tower (wiring up to 13 mm, hose up to 24 mm), because the closed hood pressed on them.
- **`cowl-panel`:** the three holes made for the old hose way in 4.6.3 are gone.

**How sure is it?**

| What | How it is known | Error |
|---|---|---|
| Shape and size of the left arm | [three product photos](https://www.fcpeuro.com/products/bmw-engine-support-left-e36-z3-11811141137), one matched camera each | 2 to 4 mm |
| Place of the left arm | four bolt pads in a photo of a bare block, 91 x 45 mm apart; the seat for the mount then comes out within 3 mm of the height found from the carrier | about 3 mm |
| Shape of the right arm | [two photos of a used one](https://www.ebay.com/itm/174390790553), older number 1136540, same engine family | about 1 mm between the two photos |
| Overall size of the right arm | the photos have no scale; fitted between block and mount | about 10 mm |
| Scoop, lip and pockets on top of the right arm | [BMW's parts drawing](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/engine/engine_suspension_damper.html), shape only | not known |
| Where the right arm bolts to the block | fitted; no photo of that side of the block | not known |
| Wall thickness of both arms (5 mm) | estimated | not known |
| Rubber mount and heat shield | shape from BMW's drawing, size from the gap between carrier and arm | about 5 mm |
| Both nozzles | measured by the whole-car model (X 280 left and right, Y 358.8, Z 849 in this folder's heights) | see there |
| Way of the hose under the hood, place of T-piece and valves | estimated, follows the underside of the hood | not known |

**Steering shaft:** with the real arm, the straight line from the column to the steering rack passes under the left arm, between arm and front axle carrier. It clears the arm's lower rear edge (X 199, Y 25, Z 370 in this folder's heights) by 12 mm, measured to the middle of the shaft. So the shaft has to be thin there, or sit lower. No photo shows this place.

Checked: every part is a closed body, and every new part was tested against all others. Nothing bites into the arms, the mounts or the closed hood. The photos belong to other people and are not stored here.

'''
r('## What changed in 4.6.4\n',new+'## What changed in 4.6.4\n')
open(D+'README.md','w').write(s)
p='overlay-check/views/engine-bay.csv';q=list(csv.reader(open(p)));n=len(q)
def a(view,src,cam,err,part,size,prop,fin,frm,scan,st,mp):q.append(['engine bay',view,src,cam,err,part,size,prop,fin,frm,scan,st,mp])
G='product photo, reference only, not shared'
a('left engine mount arm alone, three sides',G,'outline, bolt holes','2 to 4 mm','engine mount arm, left','bolt pattern 91 x 45 mm, lies on the photos within 2 to 4 mm','was a plain wedge','cast aluminum','four pads of the bare block','hidden','fixed','engine-mount-arm-left engine-mount-arm-bolts')
a('used pair of engine mount arms, from above and below','sales photo, reference only, not shared','outline, holes','0.7 px between the two photos','engine mount arm, right','flange 78 x 60 mm, overall size about 10 mm uncertain','was a plain wedge','cast aluminum','left arm beside it, gap between block and mount','hidden','fixed','engine-mount-arm-right engine-mount-heat-shield')
if not any('engine mount arm, right' in x[5] for x in q[:n]):
    with open(p,'w',newline='') as f:csv.writer(f).writerows(q)
print(n,len(q),set(map(len,q)))
