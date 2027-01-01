"""group ICP of kept draft 2.1 parts against the new scan"""
import sys,json,numpy as np
from pfit import *
from moves3 import old
G={
'filter':'oil-filter-cap oil-filter-cap-bolt oil-filter-seal oil-filter-housing filter-bracket-bolt-1 filter-bracket-bolt-2 oil-plug filter-flange-bolt oil-line-bolt oil-line-eye oil-line-nut oil-line-hose',
'filtercap':'oil-filter-cap oil-filter-cap-bolt',
'meter':'air-meter air-meter-plug air-meter-screen air-meter-plate air-meter-lid air-meter-screw-1 air-meter-screw-2 air-meter-screw-3 air-meter-elbow air-meter-cable air-meter-tie boot-clamp',
'boot':'intake-boot boot-clamp boot-clamp-rear',
'throttle':'throttle-body traction-throttle-body throttle-plate throttle-sensor throttle-sensor-plug traction-throttle-sensor traction-throttle-plug throttle-cable-bracket throttle-wheel throttle-spring throttle-bolt-1 throttle-bolt-2 throttle-bolt-3 throttle-bolt-4',
'duct':'air-duct','idle':'idle-valve idle-valve-screw idle-valve-plug idle-valve-boot idle-valve-cable idle-valve-bracket',
'steer':'steering-reservoir steering-reservoir-cap steering-reservoir-band',
'fillcap':'oil-filler-cap','dip':'dipstick','diptube':'dipstick-tube',
'rad':'radiator radiator-foam radiator-end-tank radiator-latch radiator-crimp fan-shroud radiator-vent-fitting shroud-knob',
'uhose':'upper-radiator-hose radiator-hose-clamp upper-hose-clamp-engine water-outlet','venth':'radiator-vent-hose radiator-vent-clamp radiator-vent-fitting',
'rail':'rail-hose hose-tie-front hose-tie-rear','fuelh':'fuel-hose fuel-hose-clamp fuel-pipe fuel-pipe-end fuel-pipe-sleeve',
'booster':'brake-booster booster-label','bres':'brake-reservoir brake-reservoir-ring','brcap':'brake-reservoir-cap brake-reservoir-ring brake-reservoir-cap-disc','bmc':'brake-master-cylinder',
'fuse':'fuse-box fuse-box-lid fuse-box-slide fuse-box-catch-1 fuse-box-catch-2 fuse-box-label','cruise':'cruise-actuator cruise-actuator-motor cruise-actuator-label cruise-actuator-plug cruise-cable-sleeve cruise-cable-latch cruise-actuator-bolt',
'abs':'abs-unit abs-motor abs-solenoid-cover','bpipes':'brake-pipe-front-left brake-pipe-front-right brake-pipe-rear-left brake-pipe-rear-right brake-pipe-master-front brake-pipe-master-rear',
'purge':'purge-valve purge-valve-plug purge-valve-hose purge-valve-bracket','plugs':'front-round-plug front-plug-boot rear-round-plug rear-plug-boot','plugbr':'round-plug-bracket',
'cable-duct':'cable-duct','cowl':'cowl-seal','loom':'engine-loom second-loom loom-red-band loom-white-sleeve','bell':'loom-bellows-front loom-bellows-rear loom-tie','servo':'servo-hose servo-hose-clamp servo-hose-tie','charge':'charge-cable','absloom':'abs-loom abs-wire-yellow abs-wire-green','fuseloom':'fuse-box-loom','cruisecable':'cruise-cable cruise-cable-ring',
'rearsol':'rear-solenoid rear-solenoid-body rear-solenoid-bracket','exp':'expansion-tank expansion-tank-cap','cbseal':'control-box-seal','cbox':'control-unit-box','cucover':'control-unit-cover control-unit-cover-screw','relay':'relay-cover','jump':'jump-start-cover jump-start-plus jump-start-nut','jumpc':'jump-start-cable','airpump':'secondary-air-pump pump-screw-1 pump-screw-2','apf':'air-pump-hose air-pump-filter','clg':'control-loom-grommet control-loom-outer control-loom-inner control-loom-bellows-outer control-loom-bellows-inner','dbel':'duct-bellows','dloom':'duct-loom','elr':'engine-loom-right engine-loom-right-tag','diag':'diagnostic-connector diagnostic-cap diagnostic-cap-strap','plugr':'engine-plug-right engine-plug-boot','acr':'ac-port-rear ac-port-rear-cap','acf':'ac-port-front ac-port-front-cap','aclabel':'ac-label','auxfan':'aux-fan-grille aux-fan-frame','vcg':'valve-cover-ground','rfh':'right-fender-harness right-harness-clip-1 right-harness-clip-2','rfc':'right-fender-cable','rfb':'right-front-boot right-sensor-plug','elsl':'engine-loom-sleeve engine-loom-conduit','fan':'engine-fan','lower':'lower-radiator-hose large-lower-hose','firewall':'firewall','lift':'lifting-eye'}
def gp(names,N=9000):
    ms=[old(n) for n in names.split()];A=sum(m.area for m in ms);P=[];M=[]
    for m in ms:p,n=samp(np.asarray(m.vertices),m.faces,max(150,int(N*m.area/A)));P.append(p);M.append(n)
    return np.vstack(P),np.vstack(M)
def one(k):
    P,N=gp(G[k]);u=N[:,2]>-.2;P,N=P[u],N[u];c0=cov(P,N);best=None
    for s in ((0,0,0),(8,0,8),(-8,0,8),(0,14,-15),(0,-10,10),(0,10,-28),(10,10,-8)):
        s=np.array(s,float);r=icp(P+s,N,rot=False,d0=18,d1=5)
        if r is None:continue
        t=r['t']+s;c=cov(P+t,N)
        if best is None or c[0]>best[1][0]:best=(t.round(1).tolist(),c,round(r['med'],1))
    return k,c0,best
if __name__=='__main__':
    ks=sys.argv[1:] or list(G)
    with Pool(4) as p:
        o=p.map(one,ks,chunksize=1)
    for k,c0,b in o:print(f'{k:12s} before {c0[0]:.2f} {c0[1]:5.1f} -> {b[0]} {b[1][0]:.2f} {b[1][1]:5.1f}' if b else f'{k} {c0} -')
    json.dump({k:b for k,_,b in o},open('gfit.json','w'))
