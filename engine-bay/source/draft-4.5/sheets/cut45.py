"""trim the redrawn parts where a neighbour stands in them; python3 cut45.py [names]"""
import sys;sys.path[:0]=['project/w/cad3/sheets','work']
import trimesh,manifold3d as M,numpy as np,os,shutil
from sdfkit import unman,decimate
D='project/w/d3/stl/';N='work/n45/';RAW=N+'raw/'
def man(f):
    m=trimesh.load(f);q=M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));q.merge();g=M.Manifold(q)
    if g.status()==M.Error.NoError and g.volume()>0:return g
    g=M.Manifold()
    for b in m.split(only_watertight=False):
        q=M.Mesh(np.asarray(b.vertices,'f4'),np.asarray(b.faces,'u4'));q.merge();k=M.Manifold(q)
        if k.status()==M.Error.NoError:g=g+k
    return g
def src(n):return N+n+'.stl' if os.path.exists(N+n+'.stl') else D+n+'.stl'
CUTS={
 'steering-pump':['oil-pan','oil-pan-bolts','lower-timing-case'],'steering-pump-bracket':['steering-pump','lower-timing-case','oil-pan','oil-pan-bolts','steering-pump-bolts','lower-timing-case-bolts','alternator','alternator-clamp-bolts','steering-bracket-bolts'],'ac-line-hose':['ac-suction-pipe-bracket'],
 'ac-compressor-bracket':['lower-timing-case','engine-block','ac-compressor','lower-timing-case-bolts','timing-chain-tensioner','ac-tensioner'],'oil-pan':['oil-pump'],
 'radiator':['radiator-crimp','radiator-foam','radiator-end-bars','radiator-end-clips'],'radiator-end-bars':['radiator-crimp','radiator-end-tank','radiator-end-tank-right','radiator-end-clips'],
 'duct-boot':['duct-bellows','duct-hose','cable-duct','cable-duct-lid'],'front-panel':['front-apron','front-apron-right'],'washer-tank':['washer-level-grommet','washer-tank-cap'],'washer-hose-guard':['washer-hose-rear'],
 'engine-cover-right':['valve-cover','secondary-air-elbow'],'engine-cover-left':['fuel-damper'],
 'thermostat-housing':['cylinder-head','chain-housing-nose','expansion-tank-return-hose','thermostat-housing-bolts'],
 'upper-radiator-hose':['thermostat-housing','radiator-end-tank'],'lower-radiator-hose':['radiator-lower-outlet','thermostat-housing'],
 'intake-manifold':['traction-throttle-body','fuel-injectors','manifold-nuts','fuel-lines','idle-valve','idle-valve-cable','fuel-rail','intake-air-sensor','intake-lower-cover-gasket'],
 'oil-filler-cap':['valve-cover'],'oil-filter-housing':['lower-timing-case','filter-bracket-bolt-1','oil-temperature-sensor','lower-timing-case-bolts','oil-filter-element'],'belt-tensioner':['lower-timing-case','tensioner-bolts'],'tensioner-struts':['alternator'],'steering-pump-bracket_':[],'alternator':['alternator-pivot-spacer','alternator-clamp-bolts'],'oil-filter-element':['oil-filter-cap-bolt'],'oil-filter-cap':['oil-filter-seal','oil-filter-housing','engine-loom-sleeve','oil-filter-cap-bolt'],
 'cam-adjuster':['lifting-eye','cam-adjuster-solenoid','lifting-eye-bolt','chain-housing-nose','cam-adjuster-cylinder','cam-adjuster-line-bolt','cam-adjuster-bolts'],
 'chain-housing-nose':['lifting-eye-bolt'],
 'stock-airbox-back-half':['stock-airbox-sensor-socket','stock-airbox-filter-frame-2'],'timing-cover':['valve-cover','front-cover-cable','coil-loom-channel','timing-cover-bolts','chain-housing-nose'],
 'cowl-seal':['cowl-cover','cowl-panel','cowl-pattern-left','duct-bellows','cable-holder-23'],
 'cowl-cover':['wiper-bearing-left','cowl-flange','fender-side-wall','fender-side-wall-right','wiper-damper-bush','wiper-damper-upper','cable-holder-23','cowl-intake-screws','wiper-hole-cap'],
 'firewall':['cowl-cover','brake-booster','wiper-frame-tube','cowl-panel','firewall-insulation','heater-pipe-seal','control-loom','ac-firewall-plate','cable-holder-08','cable-holder-09','cable-holder-18','front-wall-center-strut','heater-valve-plug','wiper-bearing-middle']+['plug-holder-%02d'%i for i in range(1,18)],
 'front-apron':['panel-bolt-front','front-panel'],'front-apron-right':['front-panel'],
 'expansion-tank-top':['radiator-end-tank-right','expansion-tank'],
 'firewall-insulation':['plug-holder-02','plug-holder-06','plug-holder-10','plug-holder-16'],'thermostat-housing':['cylinder-head','chain-housing-nose','expansion-tank-return-hose','thermostat-housing-bolts','cam-adjuster-cylinder'],
 'fan-shroud':['radiator'],'cowl-intake-rim-left':['cable-holder-23'],'cowl-intake-rim-right':['cowl-intake-screws'],'cowl-intake-hood':['cowl-intake-screws','cowl-clip-pin-right-2'],
}
ADD={
 'fuse-box-lid':['fuse-box-slide','fuse-box-catch-1','fuse-box-catch-2'],'brake-booster':['servo-check-valve','firewall'],'rear-plug-boot':['engine-loom'],'servo-hose-clamp':['servo-hose'],'dipstick-tube':['dipstick'],'brake-reservoir':['brake-level-plug','brake-master-cylinder'],'rear-round-plug':['brake-pipe-master-front'],
 'thermostat-housing':['upper-timing-case-nuts','lower-timing-case'],'upper-radiator-hose':['upper-timing-case-nuts'],'lower-radiator-hose':['upper-timing-case-nuts','chain-housing-nose'],
 'valve-cover':['vent-pipe','cam-adjuster-cylinder','washer-valves','lifting-eye-bolt','camshaft-sensor'],'timing-cover':['cam-adjuster','timing-cover-bolts'],'timing-cover-bolts':['valve-cover'],
 'chain-housing-nose':['lifting-eye','cylinder-head-studs','cylinder-head','upper-timing-case-plugs','cam-adjuster-cylinder'],
 'cam-adjuster':['cylinder-head','cylinder-head-studs','upper-timing-case-nuts','valve-cover','cam-adjuster-line-rings'],'cam-adjuster-solenoid':['cylinder-head'],'cam-adjuster-piston':['camshaft-sprocket-bolts','camshaft-intake'],
 'cylinder-head':['cylinder-head-studs','heater-outlet-bolts','thermostat-housing-bolts','camshaft-sensor','camshaft-sensor-bolt','valve-guides','spark-plugs','coolant-sensor','thermostat','thermostat-ring','lifting-eye-bolt','cylinder-head-bolts','upper-timing-case-nuts','camshaft-sprocket-intake','timing-chain-camshafts','camshaft-sprocket-exhaust'],
 'oil-filter-housing':['cylinder-head'],'lower-timing-case':['cylinder-head','engine-block','lower-timing-case-gasket','oil-pan-gasket','heater-return-pipe','timing-chain-tensioner'],'water-pump':['lower-timing-case','lower-timing-case-bolts','tensioner-bolts'],'belt-tensioner':['water-pump'],
 'engine-mount-arm-left':['engine-block'],'engine-mount-arm-right':['engine-block'],'engine-block':['core-plugs','engine-mount-arm-bolts','oil-pan-bolts','main-bearing-bolts','oil-pump-bolts','lower-timing-case-bolts','crank-seal-cover-bolts','main-bearing-shells','starter-motor'],
 'exhaust-manifold-front':['cylinder-head','engine-block','exhaust-gaskets'],'exhaust-manifold-rear':['cylinder-head','engine-block','exhaust-gaskets'],'exhaust-gaskets':['cylinder-head','exhaust-manifold-nuts'],'oil-pan':['oil-pan-bolts','oil-deflector','oil-pump-bolts','oil-pump-shaft','oil-pickup'],
 'timing-chain-guide':['lower-timing-case'],'oil-pump':['oil-pump-shaft','oil-pump-bolts','oil-pickup'],'oil-pickup':['oil-deflector'],'ac-compressor-bracket':['vacuum-pipe'],'intake-manifold':['cylinder-head-studs'],'traction-throttle-body':[],'fuel-rail':['intake-manifold'],
 'heater-hose-in':['heater-outlet'],'head-gasket':['cylinder-head'],'steering-pump':['steering-pump-bracket_'],
}
for k,v in ADD.items():CUTS[k]=CUTS.get(k,[])+[x for x in v if x not in CUTS.get(k,[])]
MORE={
 'engine-cover-left':['intake-manifold','fuel-damper'],
 'engine-mount-arm-left':['engine-block','engine-mount','engine-mount-nuts','oil-pan','oil-pan-gasket','oil-pan-bolts'],
 'crankshaft-sprocket':['crankshaft','timing-chain-main','oil-pump-chain'],'crankshaft':['oil-pump-chain','timing-chain-main'],'intake-manifold':['intake-port-seals','intake-stud-sleeves','cylinder-head-studs','fuel-injectors'],
 'camshaft-sprocket-exhaust':['timing-chain-main','camshaft-exhaust'],'lower-timing-case':['lower-timing-case-bolts','oil-pan-bolts'],'flywheel-bolts':['main-bearing-caps','main-bearing-shells','main-bearing-bolts'],
 'bearing-ledge-intake':['camshaft-intake','valve-lifters','camshaft-bearing-caps'],'bearing-ledge-exhaust':['camshaft-exhaust','valve-lifters','camshaft-bearing-caps'],'camshaft-bearing-caps':['camshaft-intake','camshaft-exhaust'],
 'cylinder-head':['vacuum-pipe','intake-stud-sleeves','exhaust-manifold-nuts'],'brake-reservoir-ring':['brake-level-plug'],'belt-tensioner':['lower-timing-case-bolts','water-pump-nuts'],'oil-filter-housing':['engine-block','head-gasket'],
 'oil-pan':['crank-pulley'],'camshaft-intake':['camshaft-sprocket-bolts'],'chain-housing-nose':['upper-timing-case-nuts'],'lifting-eye-bolt':['cylinder-head-studs'],'crank-seal-cover':['oil-pan-bolts','oil-pan-gasket'],
 'lower-radiator-hose':['cylinder-head-studs'],'main-bearing-shells':['engine-block'],'engine-block':['lower-timing-case-bolts','crank-sensor'],'cylinder-head-bolts':['heater-outlet-bolts'],'upper-hose-clamp-engine':['cam-adjuster-line-bolt'],'starter-solenoid':[],
 'heater-return-pipe-branch':['expansion-tank-return-hose-clamps'],'expansion-tank-return-hose-clamps':['expansion-tank-return-hose'],'heater-hose-clamps':['heater-outlet'],'head-gasket':['vacuum-pipe'],
}
for k,v in MORE.items():CUTS[k]=CUTS.get(k,[])+[x for x in v if x not in CUTS.get(k,[])]
if __name__=='__main__':
    os.makedirs(RAW+'fine',exist_ok=True)
    pt=[a for a in sys.argv[1:] if '/' in a];nm=[a for a in sys.argv[1:] if '/' not in a];wk=[n for n in CUTS if not nm or n in nm];wk=[n for n in wk if CUTS[n]];wk=wk[int(pt[0].split('/')[0])::int(pt[0].split('/')[1])] if pt else wk
    for n in wk:
        L=[b for b in CUTS[n] if os.path.exists(src(b))]
        if not os.path.exists(src(n)):print('?? no part',n);continue
        [print('?? no',b,'for',n) for b in CUTS[n] if b not in L]
        for k in('fine/',''):
            f=N+k+n+'.stl';r=RAW+k+n+'.stl'
            if not os.path.exists(f):shutil.copy(D+n+'.stl',f)
            if not os.path.exists(r) or os.path.getmtime(f)>os.path.getmtime(r)+1:shutil.copy(f,r)
            g=man(r);v=g.volume();bb=np.array(g.bounding_box()).reshape(2,3)
            for b in L:
                t=man(src(b));tb=np.array(t.bounding_box()).reshape(2,3)
                if (tb[0]>bb[1]).any() or (tb[1]<bb[0]).any() or (g^t).volume()<8:continue
                g=g-t
            q=sorted(g.decompose(),key=lambda a:-a.volume());g=M.Manifold()
            for a in q:
                if a.volume()>max(60,.004*q[0].volume()):g=g+a
            for e in(0,.003,.006,.012,.02,.04,.08):
                d=unman(g.simplify(e) if e else g)
                if (k=='' and len(d.faces)>19500):continue
                d.export(f[:-4]+'_tmp.stl');os.replace(f[:-4]+'_tmp.stl',f);d=trimesh.load(f)
                if d.is_watertight:break
            if k=='' and len(d.faces)>19500:
                d=decimate(unman(g),17500);d.export(f[:-4]+'_tmp.stl');os.replace(f[:-4]+'_tmp.stl',f);d=trimesh.load(f)
            os.utime(r,(os.path.getmtime(f)+.0,)*2);print('%-24s %-5s %6d %s  %.1f -> %.1f cm3 in %d'%(n,k,len(d.faces),d.is_watertight,v/1e3,d.volume/1e3,d.body_count),flush=True)
