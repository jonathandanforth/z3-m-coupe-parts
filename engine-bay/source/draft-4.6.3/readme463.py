import csv
D='engine-bay/';s=open(D+'README.md').read();assert '# M Coupe engine bay, draft 4.6.2' in s
def r(a,b):
    global s;assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
r('# M Coupe engine bay, draft 4.6.2\n','# M Coupe engine bay, draft 4.6.3\n')
r('850 parts of the 1999 BMW M Coupe engine bay (US S52), 2026-12-31.','863 parts of the 1999 BMW M Coupe engine bay (US S52), 2027-01-01.')
r('538 are modeled in detail, 312 are approximate.','547 are modeled in detail, 316 are approximate.')
r('| Guide shield for the sensor cables, BMW 11781744154 | not modeled yet | |','| Guide shield for the sensor cables, BMW 11781744154 | modeled in 4.6.3 | see there |') if '| Guide shield for the sensor cables, BMW 11781744154 | not modeled yet | |' in s else 0
r('**Found, not changed:** the front exhaust corner of the head really reaches about 27 mm further out, over the chain tensioner. The lower timing case and the head gasket would change with it.','**Found here, changed in 4.6.3:** the front exhaust corner of the head reaches about 27 mm further out, over the chain tensioner.')
new='''## What changed in 4.6.3

**The cylinder head is redrawn all round, and everything that touches it follows.** 93 parts changed or are new, 2 are gone (`changed-in-4.6.3.csv`). The replaced files are in `old-draft-4.6.2/`.

- **`cylinder-head`:** the front corner with the tower of the chain tensioner; an underside with six combustion chambers, flat squish areas and the holes of the deck; an intake side whose flange leans 27.5 degrees; the valley with six spark plug tubes; the rear end with its caps and plugs.
- **`valve-cover`:** one piece from the front edge over the timing chains to the rear, with eleven bolts, washers and rubber rings. The separate front cover of earlier versions (`timing-cover`, `timing-cover-bolts`) does not exist on this engine and is gone.
- **New: `valve-cover-gasket`, `valve-cover-plug-gaskets`:** the rubber loop in the rim of the cover, round every bolt and the two half-round tongues at the back, and six rings at the spark plug wells. BMW sells them as one set.
- **Ignition coils:** the plate sits 12.6 mm lower, on two rubber mounts with studs. Ground strap and screw are new.
- **`intake-manifold`:** feet, flange, injector seats and seal grooves are drawn clean on the leaning face of the head. The lumps of the scan in the tubes' roots are gone.
- **`lower-timing-case`, `timing-chain-tensioner`, `head-gasket`, `chain-housing-nose`, `cam-adjuster`:** follow the head. The tensioner screws into the head, not into the timing case.
- **`heater-outlet`:** a cast elbow with its bolts at the back of the head. The hose and its clamp meet it.
- **New at the head:** `cylinder-head-front-plug`, `-side-plug`, `-rear-plug`, `-rear-plug-ring`, `-core-plug`.
- **New: `oxygen-cable-shield`** (BMW 11 78 1 744 154) with its bolt M6 x 12.
- **`engine-block`:** the six connecting rods cut 0.1 cm3 each into the crankcase. They have about 1 mm of room now.
- **`cowl-cover`:** the waves are gone. Rear edge, tray and slopes are each one smooth surface; the round recess at the middle wiper spindle is drawn on purpose. Clips, flange and grilles moved with it.
- **Edges:** head, valve cover, lower timing case and intake manifold had edges with a fine saw tooth, left by the way they are computed. They are sharp now.

**How sure is it?**

| What | How it is known | Error |
|---|---|---|
| Head: bolt and stud places, chambers, deck outline | photos of a bare head and of the block, one matched camera each | about 1 mm |
| Head: front corner, intake side, rear end, top | five photos, one matched camera each | about 2 mm |
| Valve cover: outline, steps, bolts, necks | three photos of an S52 with its stock cover | 2 to 3 mm |
| Heater outlet | two photos of the rear corner | about 2 mm |
| Lean of the intake flange | the faces of bare studs and nuts in two photos | about 1 degree |
| Height of the manifold's stud bosses (26 mm) | nuts that stand 40 mm off a bare head | about 3 mm |
| Guide shield: outline | BMW's drawing, scaled on its bolt holes. Drawn weight 0.042 kg, listed weight 0.043 kg | about 2 mm |
| Guide shield: how far it leans back, its lower end | estimated, no photo shows it in place | not known |
| Water passages, port roofs, depth of pockets, inside of the valve cover, cutouts for the rods | estimated | not known |
| Way and cross-section of the valve cover's rubber gaskets | reasoned from edge, bolts and tongues | not known |
| Small screw plug beside the tensioner, ground strap's way, washer hoses' way | assumed | not known |
| Size of the oil sticker | made to fit its flat field | open |

Checked: none of the changed parts runs into another, apart from threads, press fits and contact faces. Crankshaft, rods, camshafts, trigger wheel and valves were moved through a full turn: nothing touches head, block or valve cover. The camshafts still graze their bearing ledges by 0.05 cm3, as before. Every part is one closed body or a set of closed pieces.

**Found, not changed:**

- **The whole engine seems to stand about 12 mm too low and 10 mm too far forward in the car,** and to be rolled 1 to 2 degrees too little. `source/engine-place-in-car.txt` has the numbers. Moving it touches most of the engine bay, so it waits for its own plan.
- The deck of the head ends 4 to 5 mm behind block and gasket.
- The fuel damper and a fuel line press up to 8 mm into the top of two intake tubes.
- The engine's heater hose still touches the heater valve and one cable clip (0.3 cm3 each), as in 4.6.2.

Photos and drawings, to look at rather than copy: [S52 built and bare, many sides](https://brentfordracing.com/2019/10/10/bmw-e36-s52-engine-swap-long-block-strip-and-planning/), [bare head of the same family](https://brentfordracing.com/2020/06/30/bmw-e36-m50-s50-m52-s52-high-performance-head-rebuild-upgrade/), [guide shield](https://bmwpartsdeal.com/parts/bmw-guide_shield-11781744154.html), [names of the oxygen sensor fixings](https://leebmann24.com/li/en/component/lambda-probe-fixings-116071).

'''
r('## What changed in 4.6.2\n',new+'## What changed in 4.6.2\n')
open(D+'README.md','w').write(s)
p='overlay-check/views/engine-bay.csv';q=list(csv.reader(open(p)));n=len(q)
for x in q:
    if x[5]=='front exhaust corner of the head' and x[11]=='open':x[11]='fixed';x[6]='was 27 mm too narrow over the chain tensioner; now within 2 mm'
S='photos of a built S52, link only';H='photo of a bare head of this engine family, link only'
def a(view,src,cam,err,part,size,prop,fin,frm,scan,st,mp):q.append(['engine bay',view,src,cam,err,part,size,prop,fin,frm,scan,st,mp])
a('S52 from the front, intake side',S,'bolts, pulleys, face of the block','1 to 2 mm','valve cover','outline, steps and bolts within 2 to 3 mm','one piece to the front edge, eleven bolts; was two parts with eight','black plastic','bore spacing 91 mm','outside agrees within 3 mm','fixed','valve-cover valve-cover-bolts valve-cover-washers')
a('S52 from the front, intake side',S,'bolts, pulleys, face of the block','1 to 2 mm','intake flange and front wall of the head','flange leans 27.5 degrees; wall ends at the line of the photo','nuts 40 mm off the head','cast aluminum','bore spacing 91 mm','hidden','fixed','cylinder-head intake-manifold manifold-nuts')
a('S52 from the front, exhaust side',S,'manifold studs, front of the block','1 to 2 mm','front exhaust corner of the head, tensioner','tower over the tensioner within 2 mm','tensioner sits in the head','cast aluminum','bore spacing 91 mm','hidden','fixed','cylinder-head timing-chain-tensioner lower-timing-case')
a('S52 rear corner, two photos',S,'rear bolts, flange','2 mm','heater outlet','elbow, neck and bolts within 2 mm','was 7 mm too far out','cast aluminum','bore spacing 91 mm','hidden','fixed','heater-outlet heater-hose-in cylinder-head-rear-plug')
a('bare head from behind',H,'head bolts, valves, guides','about 1 mm','chambers, top and rear end of the head','six chambers, six plug tubes, valley floor 46 mm below the top','','cast aluminum','bore spacing 91 mm','hidden','fixed','cylinder-head')
a('cowl cover, height map of the model itself','no photo','','','cowl cover','rear edge stuck out up to 14 mm at four places; waves up to 9 mm','one calm surface now','','','waves came from the scan','fixed','cowl-cover')
if not any('S52 rear corner' in x[1] for x in q[:n]):
    with open(p,'w',newline='') as f:csv.writer(f).writerows(q)
print(n,len(q))
