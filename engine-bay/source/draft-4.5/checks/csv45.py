import csv
K='area,view,source,camera_match,camera_error,part,size,proportions,finish,sized_from,scan_says,status,model_part'.split(',')
rows=[]
def V(view,source,cam,err,L):
    for r in L:
        r=list(r)+['']*(8-len(r));rows.append(dict(zip(K,['engine bay',view,source,cam,err]+r)))
# part,size,proportions,finish,sized_from,scan_says,status,model_part
R=('engine bay from the front, black S52 car','photo the owner sent 2026-12-29 (another car)','strut tower studs, cross-section of the front panel, engine cover edges, filter cap, front cover bolts','median 2.7 px, 2.6 mm; points left out: 3.6 px, 4.6 mm')
V(*R,[
('intake manifold, front end','front end 14 mm too long','front face sloped, is square to the engine','ok','this photo and the straight-down one solved together, gap 0.8 to 2.3 mm','same place within 4 mm at the slots','fixed','intake-manifold'),
('intake runners','ok','front three runners 8 to 18 mm too far forward and 5 mm too narrow; they bow back in the middle','ok','both photos flattened onto the engine plan','texture of the scan agrees with the photo at the slots within 4 mm','fixed','intake-manifold'),
('webs between the runners','ok','8 to 10 mm too low','ok','same','smeared','fixed','intake-manifold'),
('engine cover, left half','foot 6 to 8 mm too narrow','cut-outs for the runners stood too deep and up to 20 mm too far forward','ok','same','covers were off in the scan','fixed','engine-cover-left'),
('engine covers','ok','4 mm too far forward, 4 to 5 mm too low','black plastic, was gray','strut studs and filter cap','covers were off in the scan','fixed','engine-cover-right engine-cover-left'),
('front cover of the camshaft drive','ok','ledge, windows and bolts redrawn, now within 3 mm','ok','bolts','smeared','fixed','timing-cover'),
('front cover, third bolt at the far left','one bolt more than in the photo','','','','','open','timing-cover-bolts'),
('valve cover flange under the front cover','6 to 10 mm of flange show in the model, none in the photo','','','','','open','valve-cover'),
('oil filler cap','ok','10 mm too far left','ok','','ok','fixed','oil-filler-cap'),
('upper radiator hose','42 mm thick, was 49','ok','black rubber, was gray','radiator width','49 mm, rounded by the scan','fixed','upper-radiator-hose'),
('thermostat housing','cross pipe was missing','ok','ok','hose','pipe visible as a lump','fixed','thermostat-housing'),
('fan shroud','ok','open arch at the top was missing','ok','radiator','smeared','fixed','fan-shroud'),
('coolant tank cap','ok','15 mm too low','ok','radiator','photo and scan disagree by 14 mm in height: 8 mm left open','fixed','expansion-tank-cap'),
('duct behind the engine','lid edge 20 mm too low, middle panel 151 mm (was 134)','clip pitch and strap bolts 312 mm apart (was 329)','ok','rear wall','ends 12 to 16 mm wider than the photo','fixed','cable-duct cable-duct-lid'),
('airbox','front edge too far forward','horn 4 to 17 mm too wide, duct face about 20 mm too tall','ok','inner fender','hidden by the duct','open','stock-airbox-front-half'),
('engine conduit, seal ring of the air meter, seal of the control box','control box seal about 35 mm wide with three ridges, model narrower','','','','','open','engine-loom-conduit air-meter control-box-seal'),
('washer hoses','visible between strut tower and engine in the model, not in the photo','','','','','open','washer-hose'),
('colors','','','metals had the warm light of the scan in them; now neutral. Runners dark gray, looms and hoses black','neighbors in the same photo','scan colors carry warm light','fixed','col45'),
])
V('engine bay straight down, clean silver S52 car','photo the owner sent 2026-12-29 (another car)','strut studs, front panel, filter cap, engine covers, washer tank edge','median 5 px, 4 to 5 mm',[
('radiator','ok','top plate straight; model had it 5 to 8 mm askew','white end bars were missing','front panel','askew: scan bend','fixed','radiator radiator-end-bars'),
('washer tank','outline up to 15 mm off','creases and slanted sides redrawn','#d3d2ad, cap #cdc484','front panel and strut','not in the scan','fixed','washer-tank washer-tank-cap'),
('strut nuts','smaller on that car','','','','','photo car differs','camber-plate'),
('intake manifold','see the first photo: both agree within 3 to 8 mm','','','','','fixed','intake-manifold'),
('belt tensioner','upper eye about 1 cm off','','','fan and pulleys','hidden','fixed','tensioner-struts belt-tensioner'),
])
V('engine bay, silver roadster with the same engine','photo the owner sent 2026-12-29 (another car)','front panel, strut studs, covers','median 7 px, 7 mm; left out 8 px, 13 mm',[
('oil filler cap','about 22 mm off across','','','','agrees with the model','open','oil-filler-cap'),
('inner fender','ended at its upper edge; now rolls over','','','strut tower','cut off by the scan','fixed','front-apron'),
('front panel','ok','','black on that car, yellow on the owner\'s','','yellow','photo car differs','front-panel'),
])
V('gray car, engine bay','photo the owner sent 2026-12-29 (another car)','front panel and strut studs','median 20 px, 10 mm; hinge bolts 46 to 52 mm off, so not used for places',[('all','nothing beyond the camera error','','','','','photo car differs','')])
V('cover under the windshield, loose, six photos','photos the owner sent 2026-12-29','clip holes, 8 known from the scan','1 to 2 mm at the clip holes',[
('cowl cover','rear edge 20 mm too short','rain hood over the right intake was missing','black, was gray','clip holes','clip holes within 2 mm','fixed','cowl-cover cowl-intake-hood'),
('grilles','mesh pitch 10 mm (was 7.7)','','','clip holes','too coarse','fixed','cowl-grille'),
('soft lip along the glass','was missing','','','','smeared','fixed','cowl-glass-lip'),
('seal at the front','','drawn at Y 488, photo 475 to 485, scan 498','','','498','open','cowl-seal'),
('windshield, lower edge','12 to 15 mm too high and too far forward','','','cover','','open','master car')])
V('front end without bumper, dark green Z3, five photos','photos the owner sent 2026-12-29 (another car)','rail flanges, strut foot, wheel arch','4 to 10 mm',[
('inner fender edge','arc radius 485 mm around Y 3.9, Z 217','rolled edge and two pressed folds were missing','ok','wheel','lower part not scanned','fixed','front-apron fender-side-wall'),
('seam of the front sheet','Y 240 in the photo, 156 drawn','','','','','open','front-apron'),
('rail flange','126 mm, hole 78 mm','','','its four bolts','not scanned','fixed','left-frame-rail'),
('lower front panel, round end plates','167 mm lower than the rail flange, a guess','','','','','open','front-panel-lower'),
('ABS unit','another make on that car','','','','','photo car differs','abs-unit'),
('horns and crash tubes','horn hangs right below each rail end; crash tube about 16 mm too high','','','rail flange','','open','master car')])
V('front of the engine without the car\'s nose','photo the owner sent 2026-12-29 (newer engine type)','pulleys and radiator frame','median 20 px, 12 mm',[('all','pulleys, front cover and filter agree; tray on the left rail near Y -420 to -472 was missing','','','','','fixed','left-frame-rail')])
V('front of the bay, two photos','photos the owner sent 2026-12-29 (another car)','front panel, headlight housings, fan','4 to 8 mm',[('all','front end agrees','','front panel black there','','','photo car differs','')])
V('front of the car from below, dark red US 1999 M Coupe','photo the owner sent 2026-12-29 (another car, same type)','crossmember and rack bolts, inner ball joints','3 to 5 mm on the crossmember',[
('belt tensioners','both were the wrong kind; this car has hydraulic ones','','','belts of 1555 and 906 mm','hidden','fixed','belt-tensioner ac-tensioner tensioner-struts'),
('steering pump','pulley 14 mm further inward, 17 mm higher; body 45 mm further forward and turned 27 degrees','','','belt of 1555 mm','hidden','fixed','steering-pump'),
('air conditioning compressor','15 mm further inward, 22 mm higher','wavy front edge with screws not drawn','','belt of 906 mm','hidden','fixed','ac-compressor'),
('crankshaft pulley','toothed ring 193 mm across was missing','','','belts','hidden','fixed','crank-pulley'),
('return hose of the coolant tank','ran under the crankshaft pulley; nothing is there in the photo','','','','hidden','fixed','expansion-tank-return-hose'),
('oil pan against the crossmember','bolts of the pan 11 mm and 23 to 27 mm from their place while the crankshaft ring is within 5 mm','','','crossmember','top of the engine from the scan','open','oil-pan'),
('lower run of the air conditioning hose','','','','','','open','ac-hose-condenser')])
V('oil pan from below, two photos','photos the owner sent 2026-12-29 (other cars)','crossmember, X-brace bolts','2.7 px, 3.2 mm and 3.6 px, 2.1 mm',[
('oil pan, deep part','X -4 to 262, floor at Z 181 to 184','fins 10.6 mm apart were missing','cast gray, was dark','crossmember','not scanned','fixed','oil-pan'),
('oil pan, front','stepped at X 55 and 15; gaps now 1.3 to 2.6 mm','','','','not scanned','fixed','oil-pan'),
('drain plug','at (182, 313)','','','','','fixed','oil-drain-plug')])
V('alternator from above','photo the owner sent 2026-12-29 (another car)','filter cap, pulleys, frame rail','1 to 3 mm',[
('filter housing','bowl goes straight down 11 cm; was tapered','','','filter cap','hidden','fixed','oil-filter-housing'),
('alternator','another make on that car','','','','1 mm to the owner\'s own scan','photo car differs','alternator'),
('grommet in the frame rail','15 mm elsewhere','','','','','photo car differs','')])
H=('rear of the bay with the hood up','photo the owner sent 2026-12-29 (another car)','duct lid, clips, cowl cover, strut studs','median 3.2 px, 5.7 mm; points left out 5.8 mm')
V(*H,[
('brake fluid reservoir','20 percent too small','2 cm too low, 24 mm off across','ok','three photos solved together, spread 2 to 8 mm','smeared, top at Z 777; photos say 795','fixed','brake-reservoir brake-reservoir-cap brake-reservoir-ring'),
('brake booster and master cylinder','booster shoulder radius 125 to 133 mm','drawn level, lean 18 degrees up to the front','','same','smeared','fixed','brake-booster brake-master-cylinder'),
('dipstick ring','40 mm across','35 mm too low, 19 mm off across','red','same','lost in the scan','fixed','dipstick'),
('fuse box lid','lower ledge was missing','','ok','duct lid','ledge at Z 759, agrees','fixed','fuse-box-lid'),
('straps and bolts of the duct','ok','','black there, silver in the first photo and in the model','','silver','photo car differs','duct-strap-left'),
('cap in the control unit box','rounder in the photo','','','','','open','control-unit-fan'),
('cable loom in the control unit box','higher and straighter in the photo','','','','','open','control-loom'),
('sleeve by the fuse box','about 25 mm lower there','','','','','photo car differs','loom-white-sleeve'),
('duct, clips, cowl cover, grilles, stripes of the engine cover','ok, 1 to 8 mm','','','','ok','fixed','')])
S='photo the owner sent 2026-12-29: disassembled engine of the same type, not stock inside'
V('engine block from the front, loose',S,'bores, deck, oil pan face','2 to 4 mm',[
('engine block','12 mm too long at the rear','cylinders 7 mm too far forward','cast iron gray','bore 86.4, spacing 91, deck height 211.4','hidden','fixed','engine-block'),
('timing chains and sprockets','sprocket 15 teeth, was 22; rows 17.6 mm apart','17 mm too far forward','','bore spacing','hidden','fixed','timing-chain-main crankshaft-sprocket camshaft-sprocket-intake camshaft-sprocket-exhaust'),
('pistons and rods','racing parts on that engine','','','','','photo car differs','pistons connecting-rods')])
V('engine from the front with the head on',S,'bores, head bolts, front edge of the head','2 to 4 mm',[
('cylinder head, front','rim at 283 mm from the middle of the engine','thermostat flange 30 mm too far forward','cast aluminum','block','','fixed','cylinder-head thermostat-housing'),
('valve cover','magnesium cover of another model there; stock cover kept','front end was flat, now with two round fronts; up to 11 mm left open','','head','cover seen in the scan','open','valve-cover'),
('studs and nuts','some aftermarket there','','','','','photo car differs','')])
V('left side of the engine, loose',S,'bores through the ports, oil pan face','2 to 4 mm',[
('intake ports','35 mm too low and 36 mm too far out','','','bore spacing','hidden','fixed','cylinder-head intake-manifold'),
('bolt pads of the block','engine mount arm, intake supports and knock sensors did not meet them','','','block','hidden','fixed','engine-mount-arm-left intake-support-front intake-support-rear knock-sensors'),
('coolant pipe under the intake','','rear half and turn guessed','black, was bright metal','block','hidden','fixed','heater-return-pipe')])
V('cylinder head without covers, from above',S,'head bolts, valve springs','1 to 2 px, about 1 mm',[
('bearing ledges of the camshafts','59.4 mm wide, were 50 to 54','lean 19 degrees outward, were flat','ok','bore spacing','hidden','fixed','bearing-ledge-intake bearing-ledge-exhaust'),
('heater outlet','neck 21.5 mm','','','head','hidden','fixed','heater-outlet')])
V('oil pan from inside, with the loose intake',S,'25 bolt holes; ports and studs of the intake','holes under 2 px; intake flange 1 mm, left-out studs 3 mm',[
('oil pan bolts','25 (was 28), 61.5 mm apart (was 41)','','','block','hidden','fixed','oil-pan-bolts oil-pan'),
('oil pan, left side and rear','bulge 12 mm too shallow, filter stub 20 mm too short','','','bolt holes','hidden','fixed','oil-pan'),
('pickup pipe','24 mm thick','','','bolt holes','hidden','fixed','oil-pickup'),
('seals of the intake ports','were missing; 65 mm long','','red, checked against the engine beside it','ports','hidden','fixed','intake-port-seals'),
('intake, chamber and runners','chamber about 45 mm longer than on the two cars with this engine','runners sit lower','','flange','agrees with the two cars','photo car differs','intake-manifold')])
V('timing cases, loose',S,'bolt circles, chain opening','upper case within 2 mm, lower case 2 to 5 mm',[
('upper timing case','cup 81 mm across; was a plain box','adjuster cylinder 17 to 22 mm too far back','ok','cam spacing','front seen in the scan','fixed','cam-adjuster chain-housing-nose cam-adjuster-cylinder'),
('lower timing case','deep casting; was a flat plate','','ok','crankshaft and oil pan bolts','hidden','fixed','lower-timing-case')])
V('whole engine','scan of 2026-12-27','model against the scan','sheet metal 1 to 2 mm, top of the engine 5 mm',[('lean of the engine','2.27 degrees drawn, after an example in BMW\'s manual','','','','about 4 degrees; the front of the valve cover and the oil pan bolts in the photos also hint at more','open','engine')])
p='overlay-check/views/engine-bay.csv'
with open(p,'w',newline='') as f:w=csv.DictWriter(f,K);w.writeheader();w.writerows(rows)
from collections import Counter
print(len(rows),Counter(r['status'] for r in rows),len({r['view'] for r in rows}))
