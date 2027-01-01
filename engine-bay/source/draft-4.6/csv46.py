"""comparison table: rows for the nine open-hood photos, and the older open rows that they settle.  csv46.py [go]"""
import csv,collections,copy,sys,shutil
F='overlay-check/views/engine-bay.csv';R=list(csv.DictReader(open(F)));K=list(R[0].keys());R=[r for r in R if not r['view'].startswith('open hood, nine photos')]
def row(p,view=''):
    q=[r for r in R if r['part']==p and r['view'].startswith(view)];assert len(q)==1,(p,len(q));return q[0]
def up(p,st,view='',**k):
    r=row(p,view);r.update(k);r['status']=st
S9='nine open-hood photos solved together, 2026-12-30'
up('valve cover flange under the front cover','fixed',proportions='gone: the front of the engine sits 16 mm higher since 4.6, and the new front photo shows no flange either')
up('seal at the front','fixed',size='seal line laid along its line in seven photos in 4.6',sized_from=S9)
up('windshield, lower edge','fixed',size='final windshield of the car model; the cover ends under it',sized_from=S9)
up('oil pan against the crossmember','open',size='engine 12 mm higher over the crossmember in 4.6: that is about half of the missing 23 to 27 mm. The rest belongs to the crossmember or to that photo')
up('lean of the engine','fixed',size='2.9 degrees and 16 mm higher at its front end since 4.6 (was 2.27 degrees)',scan_says='front 8 mm higher and 5 mm further forward than drawn before: agrees',sized_from=S9)
B={k:'' for k in K};B.update({'area':'engine bay','view':'open hood, nine photos','source':'listing photos of a like 1999 car, link only','camera_match':'strut tower studs, hood lock rings, front panel holes, engine cover lettering, windshield; all nine cameras solved together','camera_error':ERR if (ERR:=open('work/resid.txt').read().strip()) else ''})
def add(part,size,prop,fin,frm,scan,st,mp):r=dict(B);r.update(part=part,size=size,proportions=prop,finish=fin,sized_from=frm,scan_says=scan,status=st,model_part=mp);R.append(r)
D='photo car differs'
add('whole bay','about 30 mm too long between hood lock rings and windshield cover, tilted by 1 degree','ok','ok','lock rings, tower studs, windshield edge','the scan stretches about 2.5 percent along the car','fixed','all')
add('engine','16 mm too low at its front end, 9 mm at its rear, 3 mm too far forward, 0.6 degrees too level','scale is right','ok','lettering and edges of the engine covers','agrees with the photos','fixed','all parts of the engine')
add('intake manifold','valleys between the tubes 10 to 17 mm deep, were 8','six arched tubes, slanted rear wall, thin ribs','ok','foot lines and crests measured in three photos at once','valleys filled in','fixed','intake-manifold')
add('intake manifold, color','ok','ok','black in the photos, gray-brown on this car','','gray-brown',D,'intake-manifold')
add('front panel','openings up to 25 mm out of place','different left and right; depressions, folded rim, step at the locks added','ok','lock rings, all nine photos','agrees','fixed','front-panel panel-plug-1 panel-plug-2 panel-plug-3')
add('front panel, color','ok','ok','black there, yellow here','','yellow',D,'front-panel')
add('washer tank','filler neck about 50 mm from its place','outline, creases and slanted sides redrawn','ok','five photos','not used on this car','fixed','washer-tank washer-tank-cap')
add('coolant tank','collar about 10 mm wider than drawn','wide grooved collar, taller cap, half ring with ENTLUEFTEN round the vent screw','light lower half; vent screw is black plastic, was brass','radiator end, three photos','same collar and light lower half','fixed','expansion-tank expansion-tank-top expansion-tank-cap expansion-tank-vent-screw')
add('oil filler cap','about 5 mm out of place','six rounded grips, dome 50 mm','ok','engine cover, two photos','ok','fixed','oil-filler-cap engine-cover-right')
add('dipstick','ring about 15 mm out of place','ok','ok','four photos','ok','fixed','dipstick dipstick-tube')
add('left engine cover','cut-outs 4 to 7 mm too low over the tubes','ok','ok','intake tubes','missing on this car','fixed','engine-cover-left')
add('crankcase vent pipe','20 mm too low, 17 mm thick (was 13)','quick lock, elbow and bellows added; ribbed conduit beside it is new','ok','four photos solved together','lumpy; a piece of it had been taken for the oil line','fixed','vent-pipe front-conduit oil-line-hose')
add('cover under the windshield','front edge up to 12 mm off','one piece with both intakes; no hood and no end walls in the intakes','ok','final windshield, seven photos','ok','fixed','cowl-cover cowl-grille cowl-grille-right cowl-seal')
add('inner fenders and strut towers','towers moved with the bay','towers smoothed, both sheets closed','ok','tower studs','sheet metal within 2 mm','fixed','front-apron front-apron-right')
add('straps of the cable duct','ok','ok','painted black, were bare metal','four photos','dark','fixed','duct-strap-left duct-strap-right duct-strap-bolts')
add('stock airbox','side tab 12 mm off','ok','ok','five photos','ok','fixed','airbox-tab stock-airbox-mount-nut')
add('wiring on the left fender','10 to 20 mm further inboard here','ok','ok','','drawn along its line in this car\'s scan',D,'fender-harness fender-cable fender-branch')
add('seal over the radiator','wider there','ok','ok','','narrow',D,'radiator-foam')
add('strut tops','ok','aftermarket camber plates here, stock there','ok','','camber plates',D,'camber-plate')
add('copper strap of the fan frame','stood in front of the panel','passes under the lip of the front panel','ok','two photos','ok','fixed','aux-fan-frame-strap front-panel')
add('rim and seal of the control unit box','25 to 35 mm too low','rim, seal, lining and plugs raised together','ok','seal line measured in four photos (1 to 2 px); the final hood then passes 15 to 22 mm above it all round, 28 to 59 before','lower and smeared there','fixed','control-box control-box-seal control-box-liner control-box-connectors fender-side-wall-right')
add('small parts','rubber stops on the fenders 10 to 14 mm higher there (they screw up and down); lifting eye bolt 10 mm, shut-off valve of the secondary air pump 13 mm, clip of the airbox lid 13 mm, right panel bolt 10 mm off','ok','ok','','unclear','open','lifting-eye-bolt secondary-air-valve secondary-air-elbow stock-airbox-cover-clip panel-bolt-front')
add('front air duct cover against the bumper','lower outer edge touched the bumper of the car model','1 cm narrower on that side, 4 mm higher, 3 mm clear (4.6.1)','ok','final bumper','','fixed','front-duct-cover')
add('painted edge under the seal, front edge of the windshield cover','painted metal showed up to 20 mm wide inside the seal; the edge ended 5 to 20 mm below the seal','lip of the cover runs up under the seal, edge stands in its slot (4.6.1)','ok','over the right fender, front left','ok','fixed','cowl-cover cowl-panel cowl-pads')
add('front bumper, rear edge','outline differs from the photos','','','','','open','front_bumper (car model)')
print(collections.Counter(r['status'] for r in R),len(R));N=[r['model_part'] for r in R[-26:]]
import json;o=json.load(open('work/R46.json'))
for m in N:
    for n in m.split():
        if n not in o:print('no part',n)
if 'go' in sys.argv:
    with open(F,'w',newline='') as f:w=csv.DictWriter(f,K);w.writeheader();w.writerows(R)
