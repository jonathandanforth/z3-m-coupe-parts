import csv
D='engine-bay/';s=open(D+'README.md').read();assert '# M Coupe engine bay, draft 4.6.3' in s
def r(a,b):
    global s;assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
r('# M Coupe engine bay, draft 4.6.3\n','# M Coupe engine bay, draft 4.6.4\n')
r('863 parts of the 1999 BMW M Coupe engine bay (US S52), 2027-01-01.','865 parts of the 1999 BMW M Coupe engine bay (US S52), 2027-01-01.')
r('547 are modeled in detail, 316 are approximate.','548 are modeled in detail, 317 are approximate.')
new='''## What changed in 4.6.4

**Both inner fenders and the front panel are redrawn as clean pressed sheets, and everything that sits on them was fitted again.** 90 parts changed, 2 of them are new (`changed-in-4.6.4.csv`). The replaced files are in `old-draft-4.6.3/`.

- **`front-apron`, `front-apron-right`:** each is one sheet on an even 1.25 mm net. Before, the tower followed the scan, the outer strip was welded on, and every clip had left a ragged cut. New: round holes, a flat seat for the front panel, the outer wall along the wheel arch with 21 spot welds, and the front wall behind the headlight with its two beads.
- **`front-panel`:** same shape as before within 0.15 mm, with flat seats under its four outer bolts and round holes.
- **`panel-bolt`, `panel-bolt-front`, new `panel-bolts-right`, new `panel-clip-nuts`:** the bolts were tilted by about 45 degrees and the right pair was missing. All four sit flat now, each with its clip nut.
- **`fender-harness`, `fender-cable` and their clips** lay up to 4 mm inside the metal. They rest on it now.
- **`harness-clip`** sat 2 cm under its loom, half inside the sheet. It is redrawn as a strap over the loom with a bolted foot.
- About 60 clips, plugs, nuts and brackets were seated on the sheet or trimmed flush. Pins and stems go through round holes.
- A raised ring without any purpose on the left inner fender is gone.

**How sure is it?**

| What | How it is known | Error |
|---|---|---|
| Outer edge and fold along the wheel arch, seat of the front panel, bolt places, beads, spot welds (left) | two photos of other cars with the front fender off, one matched camera each | about 4 mm |
| The same on the right | the left side mirrored; no photo | not known |
| Strut towers, place in the car | nine photos of a like car with its hood open, scan of this car | 3 to 6 mm |
| Bolt head and washer | one of the two photos | about 1 mm |
| Shape of the clip nuts, length of the bolts, sheet thickness (drawn 3 mm) | estimated | not known |

**Found, not changed:** low in the front wall both photos show a round hole of about 20 mm (X 637, Y -358, Z 545), and the wall goes on toward the middle to about X 576. In the model the cap of the low beam and the washer tank stand there, so that part is not drawn. One of them is off by about 1 cm.

Checked: every part is one closed body or a set of closed pieces, and nothing bites into the new sheets any more. The two photos belong to other people and are not stored here.

'''
r('## What changed in 4.6.3\n',new+'## What changed in 4.6.3\n')
open(D+'README.md','w').write(s)
p='overlay-check/views/engine-bay.csv';q=list(csv.reader(open(p)));n=len(q)
def a(view,src,cam,err,part,size,prop,fin,frm,scan,st,mp):q.append(['engine bay',view,src,cam,err,part,size,prop,fin,frm,scan,st,mp])
G='photo of another car with the fender off, reference only, not shared'
a('left inner fender from the side, gray car',G,'bolts, tower, rail, holes','1 to 8 mm','inner fender, left','edge along the wheel arch, fold, seat and holes within about 4 mm','one sheet, 21 spot welds along the arch','painted steel','strut tower and frame rail','scan shows the inside only, agrees','fixed','front-apron')
a('left inner fender from the front, silver car',G,'bolts, edge, beads','median 4 mm','front wall behind the headlight','outer edge and two beads within about 4 mm','wall was missing','painted steel','bolt places of the gray car','hidden','fixed','front-apron front-apron-right')
a('left inner fender from the front, silver car',G,'bolts, edge, beads','median 4 mm','outer bolts of the front panel','hexagon 10 mm, washer 20 mm, seat falls forward 23.5 degrees','were tilted about 45 degrees; right pair was missing','painted steel','M6 flange bolt','scan shows lumps','fixed','panel-bolt panel-bolt-front panel-bolts-right panel-clip-nuts')
a('left inner fender from the front, silver car',G,'bolts, edge, beads','median 4 mm','hole of 20 mm low in the front wall','not drawn: the low beam cap stands there in the model, about 1 cm off','','','','hidden','open','front-apron headlight-housing')
if not any('gray car' in x[1] and 'inner fender' in x[5] for x in q[:n]):
    with open(p,'w',newline='') as f:csv.writer(f).writerows(q)
print(n,len(q),len(q[0]),set(map(len,q)))
