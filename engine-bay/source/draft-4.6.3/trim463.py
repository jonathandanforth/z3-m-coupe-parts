"""neighbours of the redrawn head, trimmed with clearance. Local axes -> work/p463/{stl,light}"""
import sys,os;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import numpy as np,trimesh,manifold3d as M
from lo import lo,L
from headfin_mm import mm
from sdfkit import man,unman,decimate
from dec63 import good,closed
P='work/p463/'
def src(n,d='light'):
    f=P+d+'/'+n+'.stl'
    if os.path.exists(f) and not n in DO:return trimesh.load(f)
    t=trimesh.load('project/w/d3/%s/%s.stl'%(d,n));t.vertices=L(t.vertices);return t
DO={'oil-filter-housing':.8,'thermostat-housing':.15,'thermostat':.3,'vacuum-hoses':0}
if __name__=='__main__':
    H=man(trimesh.load(P+'head_full.stl'))
    G=H
    for n,c in DO.items():
        for d in('light','stl'):
            t=trimesh.load(P+d+'/vacuum-hoses.stl') if n=='vacuum-hoses' else src(n,d);k=mm(t);cut=H if n!='vacuum-hoses' else man(trimesh.load(P+'stl/vacuum-pipe.stl'))
            b=k.bounding_box();box=M.Manifold.cube((b[3]-b[0]+8,b[4]-b[1]+8,b[5]-b[2]+8)).translate((b[0]-4,b[1]-4,b[2]-4));cut=cut^box;x=k-cut
            if c:
                for a in np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1),(.6,.6,.5),(-.6,.6,.5),(.6,-.6,.5),(-.6,-.6,.5),(.6,.6,-.5),(-.6,.6,-.5),(.6,-.6,-.5),(-.6,-.6,-.5)]):x=x-cut.translate(tuple(a*c))
            ds=sorted(x.decompose(),key=lambda q:-q.volume());keep=[q for q in ds if q.volume()>60];x=keep[0]
            for q in keep[1:]:x=x+q
            cap=19400 if d=='stl' else 60000;u=closed(x);u=u if len(u.faces)<=cap and u.is_watertight else good(u,cap,1)
            print(n,d,'overlap',round((k^H).volume()),'removed',round(k.volume()-x.volume()),'of',round(k.volume()),'bodies',len(ds),[round(q.volume()) for q in ds[1:4]],'genus',k.genus(),x.genus(),len(u.faces),u.is_watertight,flush=True);u.export(P+d+'/%s.stl'%n)
