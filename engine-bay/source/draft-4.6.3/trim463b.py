"""lifting eye and its bolt go with the lug of the upper timing case; case and adjuster relieved round their neighbours; radiator hose kept off a nut"""
import sys,os;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import numpy as np,trimesh,manifold3d as M
from lo import lo,L
from headfin_mm import mm
from sdfkit import man,unman,decimate
from dec63 import good,closed
from scipy.spatial import cKDTree
P='work/p463/';D='project/w/d3/'
AX=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]+[(a*.58,b*.58,c*.58) for a in(1,-1) for b in(1,-1) for c in(1,-1)])
def old(n,d):t=trimesh.load(D+d+'/'+n+'.stl');t.vertices=L(t.vertices);return t if t.volume>0 else trimesh.Trimesh(t.vertices,t.faces[:,::-1],process=False)
def new(n,d='stl'):
    if n[0]=='/':return trimesh.load(n+'.stl')
    f=P+d+'/'+n+'.stl';return trimesh.load(f) if os.path.exists(f) else old(n,d)
def save(t,n,d):print(n,d,len(t.faces),t.is_watertight,round(t.volume));t.export(P+d+'/'+n+'.stl')
def trim(n,cuts):
    for d in('stl','light'):
        k=mm(new(n,d));v0=k.volume();b=k.bounding_box();box=M.Manifold.cube((b[3]-b[0]+4,b[4]-b[1]+4,b[5]-b[2]+4)).translate((b[0]-2,b[1]-2,b[2]-2))
        for m,c in cuts:
            x=mm(new(m,'stl'))^box;y=x
            if c:
                for a in AX:y=y+x.translate(tuple(a*c*1.0137))
                y=y.simplify(.03)
            k=k-y
        lim=19400 if d=='stl' else 60000;ds=sorted(k.decompose(),key=lambda q:-q.volume());print('  removed',round(v0-ds[0].volume()),'pieces',[round(q.volume(),1) for q in ds[1:5]])
        for e in(.004,.01,.02,.035,.05,.07,.09):
            z=ds[0].simplify(e);z=max(z.decompose(),key=lambda q:q.volume());u=closed(z)
            if u.is_watertight and len(u.faces)<=lim:break
        if len(u.faces)>lim:u=good(u,lim,1)
        print('  simplify',e);save(u,n,d)
if __name__=='__main__':
    for d in('stl','light'):
        # M8 x 40 with flange (BMW 11361740289), through the eye, the sleeve and into the head
        C=lambda u0,l,r,r2=None,n=64:M.Manifold.cylinder(l,r,r2 or r,n).rotate((0,90,0)).translate((u0,143.43,344.1))
        k=C(246.9,39.1,4.)+C(245.9,1.,3.,4.)+C(286.,1.2,8.7)+C(287.2,1.1,8.7,7.)+(C(287.2,6.,13/3**.5,n=6).rotate((0,0,0))^(C(287.2,4.9,7.6)+C(292.1,1.1,7.6,6.3)))-C(291.2,3.,4.3);save(closed(k),'lifting-eye-bolt',d)
        t=old('lifting-eye',d);t=t.subdivide_to_size(6.) if d=='light' else t;V=t.vertices.copy();r=np.hypot(V[:,1]-142.8,V[:,2]-345.1);w=np.clip((31-r)/19,0,1);w=(w*w*(3-2*w))[:,None];V+=w*np.array([-5,.6,-1.]);save(trimesh.Trimesh(V,t.faces,process=False),'lifting-eye',d)
    trim('lifting-eye',[('work/h463_raw',.05),('cam-adjuster-solenoid',.3)])
    trim('chain-housing-nose',[('thermostat-housing-bolts',.5),('cam-adjuster-cylinder',.3),('thermostat-housing',.4),('lifting-eye',.05),('upper-timing-case-plugs',0),('upper-timing-case-nuts',0),('lifting-eye-bolt',.1)])
    trim('cam-adjuster',[('chain-housing-nose',.05),('upper-timing-case-nuts',.5),('lifting-eye',.2),('lifting-eye-bolt',.5),('cylinder-head-studs',.3),('cam-adjuster-line-bolt',0)])
    h=old('lower-radiator-hose','light');A=mm(h);X=mm(new('upper-timing-case-nuts'))+mm(new('cylinder-head-studs'))
    def wt(V):t_=np.clip((11-V[:,1])/15,0,1);return (np.exp(-((V-(297,-4,288))**2).sum(1)/(2*40**2))*t_*t_*(3-2*t_))[:,None]
    for s in np.arange(0,12,.5):
        V=h.vertices+wt(h.vertices)*np.array([s,0,-.3*s]);v=(mm(trimesh.Trimesh(V,h.faces,process=False))^X).volume()
        if v<.01:break
    s+=.5;print('hose moved',s,v)
    for d in('stl','light'):t=old('lower-radiator-hose',d);save(trimesh.Trimesh(t.vertices+wt(t.vertices)*np.array([s,0,-.3*s]),t.faces,process=False),'lower-radiator-hose',d)
