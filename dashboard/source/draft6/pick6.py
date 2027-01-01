import sys; A=sys.argv[1:]; sys.argv=['x']
from ov6 import *
def names():
    P=[];done=set();skip={'cluster_lens','gauge_backing','heater_control_microswitch'}
    L=[(f,0) for f in sorted(glob.glob('n6/*.stl'))]+[(f,1) for f in sorted(glob.glob('w6/dash_*.stl'))]+[(f,2) for f in glob.glob(I+'*.stl')]
    for f,t in L:
        n=os.path.basename(f)[:-4]; n=n[5:] if t==1 and n!='dash_body' else n
        if n in done or n in skip or(t==1 and('duct' in n or 'pocket' in n)): continue
        done|={n,'dash_'+n}; m=trimesh.load(f); b=m.bounds
        if t==2:
            if n in('switch_row','switch_symbols') or any(k in n for k in('mat','belt','door_','seat','carpet','headl','trim_rear','roof','sun','mirror')) or b[0][1]>1700 or b[1][1]<900 or b[1][2]<430: continue
            w=any(k in n for k in('steering','column','turn_signal','wiper_st','ignition','horn','airbag_dr')); m.apply_translation(WH if w else OFF)
        P.append((n+'/'+'nwi'[t],m))
    return P
P=names()
import vtk
from vtk.util.numpy_support import numpy_to_vtk
for a in A:
    k,u,v=a.split(','); d=ray(C[k],[float(u),float(v)])[0]; o=C[k][3:6]; H=[]
    for n,m in P:
        i=o+d*3000; lo,hi=m.bounds; t0=(lo-o)/d; t1=(hi-o)/d
        if np.minimum(t0,t1).max()>np.maximum(t0,t1).min(): continue
        T=m.triangles; e1=T[:,1]-T[:,0]; e2=T[:,2]-T[:,0]; h=np.cross(d,e2); q=(e1*h).sum(1); q[abs(q)<1e-12]=1e-12; s=o-T[:,0]; U=(s*h).sum(1)/q; g=np.cross(s,e1); V=(g@d)/q; t=(e2*g).sum(1)/q; ok=(U>=0)&(V>=0)&(U+V<=1)&(t>1)
        if ok.any(): H.append((t[ok].min(),n))
    H.sort(); print(a,[(n,(o+d*t).round(0).tolist()) for t,n in H[:5]])
