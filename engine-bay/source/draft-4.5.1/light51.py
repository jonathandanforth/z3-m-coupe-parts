"""page meshes of the 4.5 parts: from the fine meshes, thinned only as far as the eye does not see it"""
import sys;sys.path[:0]=['project/w/cad3/sheets','project/w/s2']
import trimesh,numpy as np,os
from sdfkit import decimate
from multiprocessing import Pool
N='work/n51/';L='work/n51/light/';os.makedirs(L,exist_ok=True)
CAP={'alternator': 22000, 'oil-filter-housing': 12000, 'front-panel': 36000, 'washer-tank': 26000, 'radiator': 16000, 'oil-pan': 30000, 'oil-pickup': 10000, 'left-frame-rail': 14000, 'ac-hose-condenser': 7000, 'front-apron': 17000, 'front-apron-right': 17000, 'rear-inner-fender': 9000, 'rear-inner-fender-right': 9000, 'fender-side-wall': 11000, 'fender-side-wall-right': 11000, 'intake-manifold': 42000, 'cowl-cover': 42000, 'control-box-seal': 12000, 'timing-cover': 32000, 'oil-filler-cap': 22000, 'oil-filter-cap': 22000, 'cam-adjuster': 24000, 'stock-airbox-back-half': 26000, 'fan-shroud': 24000, 'expansion-tank-top': 18000, 'expansion-tank-cap': 20000, 'firewall': 18000, 'thermostat-housing': 14000, 'cable-duct': 16000, 'cable-duct-lid': 18000, 'duct-strap-left': 9000, 'duct-strap-right': 9000, 'upper-radiator-hose': 14000, 'lower-radiator-hose': 8000, 'lifting-eye': 14000, 'cam-adjuster-solenoid': 12000, 'cowl-seal': 16000, 'firewall-insulation': 8000, 'lifting-eye-bolt': 8000, 'thermostat-housing-bolts': 4000, 'duct-strap-bolts': 8000, 'cylinder-head': 26000, 'engine-block': 42000, 'valve-cover': 26000, 'lower-timing-case': 22000, 'bearing-ledge-intake': 12000, 'bearing-ledge-exhaust': 12000, 'oil-pump': 14000, 'chain-housing-nose': 16000, 'brake-reservoir': 16000, 'heater-outlet': 10000, 'oil-deflector': 9000, 'fuse-box-lid': 14000, 'exhaust-manifold-front': 16000, 'exhaust-manifold-rear': 16000, 'crankshaft': 14000, 'pistons': 12000, 'camshaft-bearing-caps': 10000, 'camshaft-intake': 10000, 'camshaft-exhaust': 10000, 'engine-cover-right': 12700, 'engine-cover-left': 12700, 'engine-loom': 12000, 'steering-pump': 14000, 'steering-pump-bracket': 12000, 'brake-booster': 14000, 'timing-chain-main': 17000, 'timing-chain-camshafts': 17000, 'valve-springs-intake': 16000, 'valve-springs-exhaust': 16000, 'fuse-box-label-print-1': 18300, 'fuse-box-label-print-2': 18000, 'fuse-box-label-print-3': 18000, 'knock-sensors': 10000, 'expansion-tank-return-hose': 12000, 'brake-master-cylinder': 12000}
def one(n):
    m=trimesh.load(N+'fine/'+n+'.stl');c=CAP.get(n,8000);k0=len(m.faces);d=m
    if k0>c:
        for q in(1,1.15,1.35,1.7):
            d=decimate(m,c*q)
            if d.is_watertight and abs(d.volume/m.volume-1)<.01:break
        else:d=m
    d.export(L+n+'.stl');d=trimesh.load(L+n+'.stl')
    from scipy.spatial import cKDTree
    p=m.sample(6000);s=d.sample(200000);e=np.percentile(cKDTree(s).query(p)[0],99)
    return n,k0,len(d.faces),d.is_watertight,round(float(e),2)
if __name__=='__main__':
    ns=sys.argv[1:] or sorted(f[:-4] for f in os.listdir(N) if f.endswith('.stl'))
    with Pool(3) as p:R=p.map(one,ns,1)
    print(sum(r[2] for r in R));print([r for r in R if not r[3]]);print(sorted(R,key=lambda r:-r[2])[:26])
