import csv,collections,copy
F='overlay-check/views/engine-bay.csv';R=list(csv.DictReader(open(F)));K=list(R[0].keys())
print(collections.Counter(r['status'] for r in R))
def row(p,view=''):
    q=[r for r in R if r['part']==p and r['view'].startswith(view)];assert len(q)==1,(p,len(q));return q[0]
T='photo from the front and photo from above solved together'
def up(p,st,view='',**k):
    r=row(p,view)
    for a,b in k.items():r[a]=b
    r['status']=st
DIF=[s for s in {r['status'] for r in R} if s not in('fixed','open')];print(DIF);DIF=DIF[0];ND='cannot be decided'
up('front cover, third bolt at the far left',ND,proportions='hidden behind the coolant tank cap here; the photo from above has a bright spot at the cover\'s corner, about 19 px away',scan_says='smeared')
up('valve cover flange under the front cover','open',proportions='lip of the cover moved 6 mm forward in 4.5.1. A strip of the camshaft adjuster still shows under it; it goes away if the engine\'s front sits 8 mm higher (see lean of the engine)',scan_says='lip about 9 mm further forward than drawn in 4.5',model_part='timing-cover')
up('airbox','fixed',size='horn was 4 to 17 mm too wide, duct face 20 mm too tall',proportions='horn, crease and arm redrawn, now within 3 to 5 mm on both photos',sized_from=T,scan_says='hidden by the duct',model_part='stock-airbox-back-half stock-airbox-resonator stock-airbox-outlet-trumpet')
r=row('engine conduit, seal ring of the air meter, seal of the control box');i=R.index(r)
a=copy.deepcopy(r);b=copy.deepcopy(r)
r.update(part='engine conduit',size='',proportions='ribs differ',scan_says='drawn after this car\'s own scan and close-ups',status=DIF,model_part='engine-loom-conduit')
a.update(part='seal ring of the air meter',size='',proportions='socket with two double rings and the two catches of the wire clips; was a plain ring',sized_from=T,status='fixed',model_part='stock-airbox-sensor-socket stock-airbox-clip-1 stock-airbox-clip-2')
b.update(part='seal of the control unit box',size='about 35 mm wide, was narrower',proportions='round bead on top, ribbed skirt down the outside, upright sheet edge under it',sized_from=T,status='fixed',model_part='control-box-seal fender-side-wall-right')
c=copy.deepcopy(r);c.update(part='steel vacuum pipe',size='',proportions='crosses the front of the engine between front cover and radiator hose; was led round the back. About 8 mm lower than in the photo, as is the whole front of the engine',sized_from='this photo; way round the right corner guessed',scan_says='',status='fixed',model_part='vacuum-pipe')
R[i+1:i+1]=[a,b,c]
up('washer hoses','fixed',proportions='were drawn between strut tower and engine; now along the outer fender on top of the wiring, then outside the control unit box to the hood hinge',sized_from=T,scan_says='not used on this car',model_part='washer-hose-main washer-hose-rear washer-hose-guard')
up('oil filler cap',ND,'engine bay, silver roadster',proportions='',sized_from='this photo is only good to 7 to 13 mm; the closer front photo agrees with the model')
up('lower front panel, round end plates','open',size='height of the end plates still a guess; lower edge raised 17 mm in 4.5.1 so it sits on the undertray')
up('cap in the control unit box',DIF,proportions='end of the secondary air pump: this car has the version with raised letters, the photo car one with a round disc',scan_says='raised letters visible',model_part='secondary-air-pump')
up('cable loom in the control unit box',DIF,proportions='higher and straighter in the photo; drawn after this car\'s own scan',scan_says='agrees with the model')
up('valve cover',DIF,'engine from the front')
up('lean of the engine','open',size='2.27 degrees drawn, after an example in BMW\'s manual. Left as it is until a tape height from ground to floor pan settles it',scan_says='about 4 degrees. Front of the engine 8 mm higher than drawn (front cover, thermostat housing, alternator), 5 mm further forward; the photo from the front points the same way')
print(collections.Counter(r['status'] for r in R),len(R))
for r in R:
    if r['status']=='open':print(' open:',r['part'],'|',r['model_part'])
with open(F,'w',newline='') as f:w=csv.DictWriter(f,K);w.writeheader();w.writerows(R)
