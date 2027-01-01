"""4.6.7: seals, sound mat, pads, heater valve cable and control loom follow the redrawn sheet"""
import json,numpy as np,trimesh,sys;from firewall467 import man,unman,M
from scipy.interpolate import PchipInterpolator as P
D='project/w/d3/';N='work/n467/';W=man(trimesh.load('work/raw_FW.stl'));J=json.load(open('work/fit467.json'));CH={}
sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def grow(k,e):return M.Manifold.batch_boolean([k]+[k.translate(tuple(e*np.array(d))) for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))],M.OpType.Add)
def box(k,p=6):
    b=np.array(k.bounding_box());return M.Manifold.cube(tuple(b[3:]-b[:3]+2*p)).translate(tuple(b[:3]-p))
def warp(n,w,fn):
    m=trimesh.load(D+w+f'/{n}.stl');m=m.subdivide_to_size(6.,max_iter=8) if 0 else m;v=m.vertices.copy();m.vertices=fn(v);return m
# heater valve cable: in front of the step instead of through it
hy=P([700,733,738,744,749.5,755.5,761,767,774,790],[0,0,-2.5,-7.5,-12.2,-12.2,-7.5,-2.5,0,0])
def heat(v):v=v.copy();v[:,1]+=hy(np.clip(v[:,2],700,790))*(1-sm((v[:,0]-150)/25));return v
def loom(v):
    v=v.copy();v[:,1]-=3.1*sm((v[:,0]+578)/28)*sm((-360-v[:,0])/38)*sm((v[:,2]-705)/35)*sm((v[:,1]-520)/50);return v
for w in('light','stl'):
    for n,t in J['mv'].items():
        m=trimesh.load(D+w+f'/{n}.stl');m.apply_translation(t);m.export(N+w+f'/{n}.stl')
    for n,fn in(('heater-valve-plug',heat),('control-loom',loom)):
        m=warp(n,w,fn);m.export(N+w+f'/{n}.stl');k=man(m);print(w,n,'over',round((k^W).volume(),1),m.is_watertight,round(k.volume()/abs(trimesh.load(D+w+f'/{n}.stl').volume),4))
    for n,e in(('firewall-insulation',.15),('cowl-seal',.1),('heater-pipe-seal',.1),('cowl-pads',.1),('cowl-panel',.15)):
        k=man(trimesh.load(D+w+f'/{n}.stl'));r=k-grow(W^box(k),e)
        if n=='firewall-insulation':r=r-grow(man(trimesh.load(N+w+'/plug-holder-06.stl')),.6)
        p=[q for q in r.decompose()];q0=len(k.decompose());v=sorted([q.volume() for q in p],reverse=True);p=[q for q in p if q.volume()>.002*k.volume()]
        r=p[0] if len(p)==1 else M.Manifold.batch_boolean(p,M.OpType.Add);m=unman(r);m.export(N+w+f'/{n}.stl');print(w,n,'bodies',q0,'->',len(p),[round(x,1) for x in v[:6]],'of',round(k.volume()),m.is_watertight,len(m.faces))
