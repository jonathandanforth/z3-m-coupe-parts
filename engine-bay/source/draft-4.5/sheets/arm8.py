"""left engine mount arm on the four bosses of the block (photo of the block's intake side), and its bolts"""
import sys;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','work']
from p3_zd import *
from p3_zd import MT
import numpy as np,trimesh,cadquery as cq
from ef2 import W,Fw,Q as Qe,H as He
from sdfkit import save,man,unman
import manifold3d as M
BO=[(82.5,0.),(83.,-45.),(-7.5,0.),(-8.,-46.)];q0=116.7
def arm():
    x,y,z=MT[0];Qn=np.array(Qe);F_=np.array(Fw);H_=np.array(He);top_=np.array((x,y,z+47.2));P0=[np.ravel(W(u,q0,h)) for u,h in BO];c=sum(P0)/4
    pad=cq.Workplane(cq.Plane(origin=tuple(c),xDir=tuple(F_),normal=tuple(Qn))).polyline(rnd([(-57,-34),(57,-34),(57,34),(-57,34)],11)).close().extrude(12);sh=cyl(top_,(0,0,1),12,31)
    h0=c+Qn*7+F_*-6;E=top_+np.array((0,0,6));K=h0*.45+E*.55+np.array((0,0,-9.));R=[h0,K,(K+E)/2+np.array((0,0,-3.)),E];Z_=((92,54),(58,34),(48,25),(48,11));S=[];W_=[]
    for k,q in enumerate(R):
        t=unit(R[min(k+1,3)]-R[max(k-1,0)]);w=unit(np.cross(t,F_));w=w*np.sign(w[2]);f=unit(np.cross(w,t));f=f*np.sign(f@F_);W_.append((q,w,f));a,b=Z_[k];S.append(cq.Wire.makePolygon([V(*map(float,q+f*i*a/2+w*j*b/2)) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))],close=True))
    web=cq.Workplane(obj=cq.Solid.makeLoft(S,True));b=sfuse(pad,sh,web);pk=[]
    for i in(-1,1):
        T=[]
        for k,(q,w,f) in enumerate(W_):
            g=.12 if k==0 else(.55 if k==3 else 0);r=R[1] if k==0 else R[-2];p=q+(r-q)*g;a,bh=Z_[k];bh=bh if k<3 else 17;T.append(cq.Wire.makePolygon([V(*map(float,p+f*i*(a/2-5+e*12)+w*j*(bh/2-6 if bh>20 else bh/2-3.5))) for e,j in((0,-1),(1,-1),(1,1),(0,1))],close=True))
        pk.append(cq.Workplane(obj=cq.Solid.makeLoft(T,True)))
    ct=[cyl(q-Qn*20,Qn,60,4.4) for q in P0]+[cyl(q+Qn*12,Qn,60,9.6) for q in P0]+[cyl(top_-np.array((0,0,5)),(0,0,1),40,5.3),cyl(top_+np.array((0,0,12)),(0,0,1),40,14),cyl((157-14.6,-86-49.2,356-14.7),(146,492,147),260,18.6),cyl((170.6,-40,369.7),(146,492,147),54,38.5)]
    return big(scut(b,*pk,*ct))
def bolts():
    Qn=np.array(Qe);return compound([fuse(hexb(np.ravel(W(u,q0,h))+Qn*12.1,Qn,13,7.5,fl=16.5,flh=1.8),cyl(np.ravel(W(u,q0,h))-Qn*18,Qn,31,3.9)) for u,h in BO])
def mesh_(w,tol):cq.exporters.export(w,'work/_a8.stl',tolerance=tol,angularTolerance=.12);return trimesh.load('work/_a8.stl')
if __name__=='__main__':
    save(mesh_(arm(),.05),'engine-mount-arm-left',12000,fine=30000)
    b=mesh_(bolts(),.04);o=trimesh.load('project/w/d3_44/stl/engine-mount-arm-bolts.stl');r=[x for x in o.split() if x.bounds.mean(0)[0]<-20];t=trimesh.util.concatenate([b]+r);print('bolts',t.body_count,t.is_watertight,len(t.faces));t.export('work/n45/engine-mount-arm-bolts.stl');t.export('work/n45/fine/engine-mount-arm-bolts.stl')
