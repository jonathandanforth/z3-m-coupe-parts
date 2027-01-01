exec(open('hit58.py').read().split("N='turn")[0])
import os
D='dashboard/stl/'; L=[D+x+'.stl' for x in('driver_cover','dash_body','instrument_cluster','cluster_rings','front_panel','instrument_tunnel')]+[I+x+'.stl' for x in('knee_panel','ignition_ring_antenna')]+sys.argv[1:]
Z=np.eye(4)
def vol(a,b):
    x=a^b; 
    if x.volume()<.5: return '-'
    bb=x.bounding_box(); return f'{x.volume():.0f} ({max(bb[3]-bb[0],bb[4]-bb[1],bb[5]-bb[2]):.0f}mm)'
for p in L:
    if not os.path.exists(p): print(p,'none'); continue
    for dz in((0,-25) if 'dashboard' in p else (0,)):
        M=np.eye(4); M[2,3]=dz; a,t=mf(p,M)
        if a.status()!=m3.Error.NoError: print(p.split('/')[-1],a.status(),t.is_watertight); continue
        print(p.split('/')[-1],dz,'5.7:',*[vol(cur[k],a) for k in cov],'| 5.8:',*[vol(cov[k],a) for k in cov],'gap',*[round(cov[k].min_gap(a,40),1) for k in cov])
