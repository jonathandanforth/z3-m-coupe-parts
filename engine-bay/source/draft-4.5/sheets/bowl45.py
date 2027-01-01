"""oil filter housing: the bowl goes straight down to about Z 560, as in the photo from above; it had tapered away at 575"""
import sys;sys.path[:0]=['project/w/cad3/sheets']
from sdfkit import *
import manifold3d as M
m=trimesh.load('project/w/d3_44/stl/oil-filter-housing.stl');k=man(m)
def rev_(c0,c1,prof,n=160):
    """turned solid along the line c0 (top) to c1 (bottom); prof (radius, distance down)"""
    c0,c1=np.array(c0,float),np.array(c1,float);a=(c1-c0)/np.linalg.norm(c1-c0);e1=np.cross(a,(0,1,0));e1/=np.linalg.norm(e1);e2=np.cross(a,e1);t=np.linspace(0,2*np.pi,n,endpoint=False)
    V=[c0+a*prof[0][1]]+[c0+a*h+r*(np.cos(q)*e1+np.sin(q)*e2) for r,h in prof for q in t]+[c0+a*prof[-1][1]];F=[];q=len(prof)
    for i in range(n):
        j=(i+1)%n;F.append((0,1+j,1+i));F.append((len(V)-1,1+(q-1)*n+i,1+(q-1)*n+j))
        for p in range(q-1):a0,b0=1+p*n+i,1+p*n+j;F+=[(a0,b0,b0+n),(a0,b0+n,a0+n)]
    t_=trimesh.Trimesh(np.array(V),np.array(F),process=False);t_.fix_normals();return man(t_)
T0,B0=(54.2,-171.0,664.),(55.6,-172.5,560.5);L=np.linalg.norm(np.array(T0)-B0)
fil_=[(44.4+5*np.cos(a),L-5+5*np.sin(a)) for a in np.linspace(0,np.pi/2,7)]
out=rev_(T0,B0,[(50.4,0),(50.0,30),(49.4,L-5)]+fil_[1:]+[(20,L+1.5)] if 0 else [(50.4,0),(50.0,30)]+fil_+[(20,L+2.5)])
inn=rev_(T0,B0,[(43.4,-30),(43.4,20),(42.9,L-5.2),(18,L-4.6)])
import subprocess
# outer rib toward the flange, seen in the photo running down the right side
a=np.radians(8);d=np.array((np.cos(a),np.sin(a),0));p=np.array(T0)+d*49.6
rb=M.Manifold.cube((5.2,3.6,86)).translate((-1.4,-1.8,-90)).rotate((0,0,8)).translate(tuple(p))
r=(k+(out+rb))-inn;r=max(r.decompose(),key=lambda x:x.volume());t=unman(r);print(t.is_watertight,len(t.faces),t.bounds.round(1).tolist(),round(t.volume/1e3,1),round(m.volume/1e3,1));t.export('work/ofh.stl')
import os
save(t,'oil-filter-housing',18000,fine=40000)
# paper cartridge 83 x 42 x 104 mm (Mann HU 925/4 x), pleated, felt rings at both ends
ax=(np.array(T0)-B0)/L;bot=np.array(B0)+ax*5.6;n=76;H_=104.
def star(ro,ri,w):
    P=[]
    for i in range(n):
        c=2*np.pi*i/n;h=np.pi/n
        P+=[((ri)*np.cos(c-h*.62),(ri)*np.sin(c-h*.62)),((ri)*np.cos(c-h*.38),(ri)*np.sin(c-h*.38)) ,(ro*np.cos(c-h*.16),ro*np.sin(c-h*.16)),(ro*np.cos(c+h*.16),ro*np.sin(c+h*.16)),(ri*np.cos(c+h*.38),ri*np.sin(c+h*.38))]
    return P
def ex(poly,h0,h1):return M.Manifold.extrude(M.CrossSection([np.array(poly)]),h1-h0).translate((0,0,h0))
cir=lambda r,q=128:[(r*np.cos(a),r*np.sin(a)) for a in np.linspace(0,2*np.pi,q,endpoint=False)]
pl=(ex(star(40.6,24.2,0),2.6,H_-2.6)-ex(cir(23.8),0,H_))+(ex(cir(24.8),2.6,H_-2.6)-ex(cir(22.6),0,H_))
for h in(0,H_-3):pl=pl+(ex(cir(41.5),h,h+3)-ex(cir(21),h-1,h+4))
t=unman(pl);z=np.array((0,0,1.));T_=trimesh.geometry.align_vectors(z,ax);T_[:3,3]=bot;t.apply_transform(T_);print('element',t.is_watertight,len(t.faces),t.bounds.round(1).tolist())
save(t,'oil-filter-element',19000,fine=30000)
