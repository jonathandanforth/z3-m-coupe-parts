"""4.6.7: everything that passes the firewall or sits on it, seated on the redrawn sheet. Clips and plugs slide along the sheet's normal until only their barrel is in it, the barrels get round holes, soft parts follow the sheet."""
import sys,os,json;from firewall467 import *
import firewall467 as F
from scipy.ndimage import minimum_filter1d as mf
D='project/w/d3/';N='work/n467/'
for w in('light','stl'):os.makedirs(N+w,exist_ok=True)
def rd(n,w='light'):
    q=man(trimesh.load(D+w+f'/{n}.stl'));return q
grow=lambda k,e:M.Manifold.batch_boolean([k]+[k.translate(tuple(e*np.array(d))) for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))],M.OpType.Add)
k0,f,hs,o=build();W0=man(world(k0));print('sheet',W0.num_tri())
# top edge stays below the cowl cover
cov=rd('cowl-cover');g=M.Manifold.batch_boolean([cov.translate(t) for t in((0,0,0),(0,.5,-.5),(0,-.5,-.5),(0,0,-1.))],M.OpType.Add)^W0;V=g.to_mesh().vert_properties[:,:3];wv=W0.to_mesh().vert_properties[:,:3]
xx=np.arange(-700,701,4.);top=np.array([ip(a,np.sort(o[:,0]),o[np.argsort(o[:,0]),1]) if 0 else max([wv[abs(wv[:,0]-a)<4][:,2].max()] if (abs(wv[:,0]-a)<4).any() else [470]) for a in xx]);z=np.full(len(xx),np.inf)
for i,a in enumerate(xx):
    q=V[abs(V[:,0]-a)<5]
    if len(q):z[i]=q[:,2].min()-.9
hit=np.isfinite(z);c=np.where(hit,np.minimum(z,top),top);c=np.where(abs(xx)>688,top[abs(xx)<688].min()*0+c,c);far=np.array([abs(xx[hit]-a).min() for a in xx]);c=mf(c,3);c=G1(c,2.);c=np.where(hit,np.minimum(c,np.where(hit,z,1e9)),c);c=c+12*sm((far-14)/22)
ok=abs(xx)<686;h0=np.where(hit&(xx<-640))[0];zl=z[h0[0]];c=np.where(xx<-650,np.interp(xx,[-720,xx[h0[0]],-650],[zl-16,zl-.2,float(np.interp(-650,xx,c))]),c);h1=np.where(hit)[0][-1];c=np.where(xx>xx[h1]-10,np.interp(xx,[xx[h1]-10,xx[h1],720],[float(np.interp(xx[h1]-10,xx,c)),z[h1]-.4,z[h1]-3]),c);cut=np.c_[xx[ok],c[ok]];cut=np.vstack([[-720,cut[0,1]],cut,[720,cut[-1,1]]]);cut=np.vstack([[-720,900],cut[:0],cut]) if 0 else cut
print('top edge lowered by up to',np.nanmax(np.where(hit,top-c,0)).round(1))
# clips
WF=W0
TH={'cable-holder-08':30,'cable-holder-09':60,'cable-holder-18':8,'cable-holder-23':30,'cable-holder-28':30,'plug-holder-11':30,'heater-valve-plug':.5,'plug-holder-14':60,'front-wall-center-strut':.5}
CL='cable-holder-08 cable-holder-09 cable-holder-18 cable-holder-23 cable-holder-28 plug-holder-02 plug-holder-05 plug-holder-06 plug-holder-07 plug-holder-08 plug-holder-09 plug-holder-11 plug-holder-12 plug-holder-13 plug-holder-14 plug-holder-16 heater-valve-plug front-wall-center-strut'.split()
OFF={'plug-holder-05':(0,0,8.5),'plug-holder-09':(3,0,13),'plug-holder-06':(0,0,8)};pins=[];mv={}
CL=[n for n in CL if n not in('cable-holder-18','cable-holder-28','plug-holder-02','plug-holder-16','heater-valve-plug','cable-holder-23')]
pins+=[(-112,708,3.7),(96,710,3.7),(258,585,7.3),(384,810,3.8)]
for n in CL:
    o_=np.array(OFF.get(n,(0,0,0)),float);k=rd(n).translate(tuple(o_));_b=k.bounding_box();W0=WF^M.Manifold.cube(tuple(np.array(_b[3:])-_b[:3]+20)).translate(tuple(np.array(_b[:3])-10));h=k^W0;b=np.array(h.bounding_box()).reshape(2,3).mean(0);nn=nrm(f,b[0],b[2],3.);d=np.array([nn[0],-nn[2],nn[1]]);a0=h.volume()/TW;s=0
    def rmax(h):
        r=0
        for q in h.decompose():
            if q.volume()<.5:continue
            v=q.to_mesh().vert_properties[:,:3];r=max(r,np.hypot(*(np.ptp(v,0)[[0,2]]))/2/1.414)
        return r
    if n in('cable-holder-18','heater-valve-plug','front-wall-center-strut','cable-holder-23','cable-holder-28','plug-holder-02','plug-holder-16'):   # no barrel: shortest way out of the sheet
        best=None
        for a in np.radians(np.arange(0,360,20)):
            for e in np.radians((-60,-30,0,30,60)):
                u=np.array([np.cos(a)*np.cos(e),np.sin(a)*np.cos(e),np.sin(e)])
                for q in np.arange(.25,(best or 8)+.01,.25):
                    if (k.translate(tuple(u*q))^W0).volume()<.5:best=q-.25 if q>.25 else .1;d=u;s=q;break
        if best is None:print(n,'no way out');s=0
    else:
        while s<6 and rmax(k.translate(tuple(d*s))^W0)>3.8:s+=.2
    k=k.translate(tuple(d*s));mv[n]=(d*s+o_).round(3).tolist();h=k^W0;p=[]
    for q in h.decompose():
        if q.volume()<8:continue
        v=q.to_mesh().vert_properties[:,:3];c_=(v.max(0)+v.min(0))/2;r=np.hypot(np.hypot(v[:,0]-c_[0],(v[:,1]-c_[1])*0),v[:,2]-c_[2]).max()+.12;p.append((float(c_[0]),float(c_[2]),float(r)))
    p=[q for q in p if q[2]<4.7]
    if n not in('heater-valve-plug','front-wall-center-strut'):pins+=p
    print(n,'moved',round(s,1),'mm along',d.round(2),'area in sheet',round(a0),'->',round(h.volume()/TW),'holes',[(round(a),round(b),round(2*r,1)) for a,b,r in p])
k1,f,hs,o=build(pins,cut[1:-1] if 0 else cut)
w=man(world(k1))
def rod(a,b,r,e=14):
    a,b=np.array(a,float),np.array(b,float);u=(b-a)/np.linalg.norm(b-a);m=trimesh.creation.cylinder(r,segment=[a-u*e,b+u*e],sections=96);return man(m)
# two clips go through the steep side of the step: holes along their own shanks

for n,a,b,r in(('cable-holder-18',(213,500.4,712.9),(229,495.5,713.6),3.8),('cable-holder-28',(205.5,484.5,773.5),(213.5,467,773.9),3.9)):
    u=np.subtract(b,a)/np.linalg.norm(np.subtract(b,a));w=w-rod(a,b,r,5);k=rd(n);s=0
    while s<6 and (k.translate(tuple(u*s))^w).volume()>1:s+=.2
    mv[n]=(u*s).round(3).tolist();print(n,'slid',round(s,1))
m=unman(w);m.export('work/raw_FW.stl');json.dump(dict(pins=pins,mv=mv,cut=cut.tolist()),open('work/fit467.json','w'))
print('sheet with holes',len(m.faces),m.is_watertight,'bodies',[round(q.volume()) for q in w.decompose()][:5],m.bounds.round(1).tolist(),'genus',w.genus())
