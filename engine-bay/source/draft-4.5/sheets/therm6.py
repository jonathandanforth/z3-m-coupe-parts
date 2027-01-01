"""thermostat housing after photo 4 (loose casting) and photo 2 (its seat on the head): flange with round mouth and square passage, cross pipe where the scan has it. Engine coordinates."""
import sys,os;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','work']
import numpy as np,trimesh
from sdfkit import *
from pan5 import tocar
import cadquery as cq
from pump5 import many,hexbolt
UB=269.9;UF=277.6;MQ,MH=72.2,251.5
HO=[(86.4,289.5),(43.7,291.2),(48.4,219.1),(98.5,219.4),(146.3,259)]
PAS=[(114,220.5),(132,219.8),(143.3,222),(144.6,245.3),(116,257)]
PATH=np.array([(321.6,9.5,283.6),(320.6,25,283.4),(318.4,45,281.8),(314.5,65,277.8),(311.4,85,271.4),(309.6,105,262.4),(309.8,125,251.4),(310.6,145,239.4),(311,166,226.4)])
def path(n=60):
    from scipy.interpolate import CubicSpline
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(PATH,axis=0),axis=1))];return CubicSpline(s,PATH)(np.linspace(0,s[-1],n)),s[-1]
def housing(h=.8):
    P,lo,n=grid((UB-2,-4,200),(346,186,308),h);u,q,z=P[...,0],P[...,1],P[...,2];Q2,Z2=q[0],z[0]
    C,L=path();D=np.full(u.shape,1e3,'f4');S=np.zeros(u.shape,'f4');d=L/(len(C)-1)
    for i,(a,b) in enumerate(zip(C,C[1:])):
        v=b-a;t=((P-a.astype('f4'))@v.astype('f4'))/(v@v);tc=np.clip(t,0,1);r=np.linalg.norm(P-a.astype('f4')-tc[...,None]*v.astype('f4'),axis=-1);k=r<D;D=np.where(k,r,D);S=np.where(k,(i+tc)*d,S)
    ta=(C[1]-C[0])/np.linalg.norm(C[1]-C[0]);tb=(C[-1]-C[-2])/np.linalg.norm(C[-1]-C[-2]);end=np.maximum(-((P-C[0].astype('f4'))@ta.astype('f4')),(P-C[-1].astype('f4'))@tb.astype('f4'))
    e=np.minimum(S,L-S);rib=-.7*np.clip((29-e)/3,0,1)                    # five ridges on each hose neck
    pipe=smax(D-20.9-rib,end,.8)
    hull=np.full(Q2.shape,1e3,'f4')
    # outline of the flange: around the five bolts, the mouth and the passage
    import scipy.spatial as sp
    pts=np.vstack([np.c_[a+r*np.cos(t),b+r*np.sin(t)] for a,b,r in [(*p,8.6) for p in HO]+[(MQ,MH,40.5)]+[(*p,6.) for p in PAS] for t in [np.linspace(0,2*np.pi,24,endpoint=False)]]);hu=pts[sp.ConvexHull(pts).vertices];fl=np.broadcast_to(inpoly(Q2,Z2,hu).astype('f4'),u.shape)
    # waist between the upper bolts and the passage, as in the photo
    A=smax(fl,np.maximum(UB-u,u-UF),1.)
    rm=np.hypot(q-MQ,z-MH);barrel=smax(rm-37.6-np.clip(UF+4-u,0,4)*.3,np.maximum(UB-u,u-303.),9.);A=smin(A,barrel,4.)
    ps=np.broadcast_to(inpoly(Q2,Z2,PAS).astype('f4'),u.shape);ch=smax(ps-4.6,np.maximum(UB-u,u-309),4.);A=smin(A,ch,4.)
    A=smin(A,np.maximum(pipe,-1e3),7.);A=np.where(e<27,np.minimum(np.maximum(A,end),np.maximum(A,end)),A)
    A=smin(A,smax(np.hypot(u-309,q-128)-9.,np.maximum(255-z,z-283.),1.2),3.)                                       # round boss on the pipe, from the scan
    for a,b in HO:A=smax(A,-np.maximum(np.maximum(np.hypot(q-a,z-b)-7.4,UF-u),u-292.),.5)                                            # room for the bolt heads
    I=smin(D-17.2,smax(rm-33.6,u-297.,6.),5.);I=np.where(u<UB+3,np.minimum(rm-33.6,1e3),I);I=smin(I,smax(ps-.4,u-304,3.),2.)
    A=smax(A,-I,.8);A=np.maximum(A,UB-u)
    k=man(polish(mesh(A,lo,h,n),A,lo,h,n))
    for c,t in((C[0],ta),(C[-1],-tb)):
        T=np.eye(4)[:3];T[:3,:3]=trimesh.geometry.align_vectors((0,0,1),t)[:3,:3];T[:,3]=c;R=M.Manifold()
        for i in range(5):R=R+M.Manifold.cylinder(1.5,20.1,21.7,96).translate((0,0,.4+4.9*i))+M.Manifold.cylinder(1.,21.7,21.7,96).translate((0,0,1.9+4.9*i-.001))+M.Manifold.cylinder(1.5,21.7,20.1,96).translate((0,0,2.9+4.9*i-.002))
        R=R-M.Manifold.cylinder(40,17.6,17.6,96).translate((0,0,-2));k=k+R.transform(T)
    for a,b in HO:k=k-M.Manifold.cylinder(40,3.4,3.4,32).rotate((0,90,0)).translate((250,a,b))
    return big(unman(k))
if __name__=='__main__':
    h=float(sys.argv[1]);t=housing(h);print(t.is_watertight,len(t.faces),t.bounds.round(1).tolist(),round(t.volume/1e3,1));t.export('work/lo_thermostat-housing.stl')
    if len(sys.argv)>2:
        save(tocar(t),'thermostat-housing',19000,fine=90000)
        many([hexbolt((UF+.05,a,b),(1,0,0),UF-251,hh=5.6,fl=7.) for a,b in HO],'thermostat-housing-bolts',9000)
        from ef2 import W,Fw,Q,H
        def lo_(n):f=f'project/w/d3_44/stl/{n}.stl';m=trimesh.load(f if os.path.exists(f) else f.replace('_44',''));m.vertices=(m.vertices-W(0.,0,0))@np.c_[Fw,Q,H];m.invert() if m.volume<0 else None;return m
        for nm,D,ub in(('thermostat',65.6,269.4),('thermostat-ring',66.9,269.7)):
            m=lo_(nm);print(nm,m.bounds.round(1).tolist());c=m.bounds.mean(0);s=D/(m.bounds[1][1:]-m.bounds[0][1:]).max();v=(m.vertices-c)*np.array((1.15 if nm=='thermostat' else 1.,s,s))
            v[:,1:]+=(MQ,MH);v[:,0]+=ub-v[:,0].max();m.vertices=v;print(nm,m.is_watertight,m.bounds.round(1).tolist());m.export(f'work/lo_{nm}.stl');tocar(m).export(f'work/n45/{nm}.stl');tocar(m).export(f'work/n45/fine/{nm}.stl')
