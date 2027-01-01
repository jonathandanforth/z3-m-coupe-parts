"""4.6.3: small parts that meet the new valve cover: vent pipe 1 mm out, cable boot beside it, lifting eye with its bolts, right engine cover. Local axes, writes work/p463"""
import sys,os;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import numpy as np,trimesh,manifold3d as M
from sdfkit import man,unman
from lo import lo
O='work/p463/';sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def bent(n,d):
    t=trimesh.load(O+d+'/lifting-eye.stl') if n=='lifting-eye' else lo(n,'project/w/d3/%s/'%d);v=t.vertices.copy()
    if n=='vent-pipe':v[:,1]+=1.2*sm((v[:,2]-330)/40)
    if n=='front-cover-cable':v[:,1]+=11.*sm((v[:,2]-320)/50);v[:,2]-=1.*sm((v[:,2]-320)/50)
    t.vertices=v;return t
OUT=lambda d='stl':{n:man(bent(n,d)) for n in('vent-pipe',)}
if __name__=='__main__':
    cv=man(trimesh.load(O+'stl/valve-cover.stl'));cl=man(trimesh.load(O+'light/valve-cover.stl'));cv=cv+cl
    off=lambda g:M.Manifold.batch_boolean([cv.translate(tuple(g*np.array(d))) for d in((0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))],M.OpType.Add)
    for d in('stl','light'):
        for n in('vent-pipe','front-cover-cable','lifting-eye','engine-cover-right'):
            t=bent(n,d)
            if n in('lifting-eye','engine-cover-right'):
                k=man(t);x=max((k-off(.6)).decompose(),key=lambda x:x.volume());t=unman(x);print(n,'lost',round(k.volume()-x.volume(),1),'mm3')
            t.export(O+d+'/'+n+'.stl');print(d,n,len(t.faces),t.is_watertight)
    from headfin_mm import mm
    from dec63 import closed
    B=mm(trimesh.load(O+'stl/valve-cover-bolts.stl'));B=M.Manifold.batch_boolean([B.translate(tuple(.15*np.array(a))) for a in((0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0))],M.OpType.Add)
    B=B+mm(trimesh.load(O+'stl/lifting-eye-bolt.stl'))
    for d in('stl','light'):
        k=mm(trimesh.load(O+d+'/cylinder-head-studs.stl'));x=k-B;q=closed(x);q.export(O+d+'/cylinder-head-studs.stl');print('studs',round(k.volume()-x.volume(),1),len(k.decompose()),len(x.decompose()),len(q.faces),q.is_watertight)
    # plug clips under the tray of the cowl cover, a hair lower
