"""4.6.3: room for the big ends of the connecting rods at the foot of the cylinders (all six touched the crankcase wall at 60 deg before and after top dead centre). Scallops follow the swept rod with 1 mm of air. Car axes -> work/n463/{stl,light}"""
import sys;sys.path[:0]=['project/w/s3','work/cad3p','project/w/cad3/sheets','work','project/w/s2/t46/new']
import turn46 as T,sweep as S,numpy as np,trimesh,math,os,manifold3d as M
from dec63 import good
from sdfkit import man,unman
def relief(i,dg=2.):
    o=[]
    for d in np.arange(34,82.1,dg):
        a=S.place(i,math.radians(d));b=a.bounding_box();c=(b[1]+b[4])/2
        bx=M.Manifold.cube((60.,26.,40.)).translate((52.,c-13.,30.));q=a^bx
        if q.volume()<1:continue
        for p in q.decompose():
            h=p.hull();v=np.asarray(h.to_mesh().vert_properties[:,:3]);m=v.mean(0);s=np.array([(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)])*(1.,1.2,1.)*.9
            o.append(M.Manifold.hull_points(np.vstack([v+e for e in s]).astype('f4')))
    k=M.Manifold.batch_boolean(o,M.OpType.Add);return k+k.mirror((1,0,0))
if __name__=='__main__':
    R=sum([relief(i) for i in range(1,6)],relief(0));E0=T.eng(np.zeros((1,3)))[0];A=np.array([T.eng(np.eye(3)[j:j+1])[0]-E0 for j in range(3)]).T;Ai=np.linalg.inv(A);print('scale',np.linalg.det(A).round(5))
    g=R.to_mesh();V=(np.asarray(g.vert_properties[:,:3])-E0)@Ai.T;r=trimesh.Trimesh(V,g.tri_verts,process=False);r=r if r.volume>0 else trimesh.Trimesh(V,np.asarray(g.tri_verts)[:,::-1],process=False);R=man(r)
    for d,c in(('stl',19600),('light',None)):
        t=trimesh.load('project/w/d3/%s/engine-block.stl'%d);k=man(t);x=(k^R).volume();k=k-R;p=sorted(k.decompose(),key=lambda q:-q.volume());m=unman(p[0]);q=good(m,c or min(80000,max(len(t.faces),20000)+6000));q.export('work/n463/%s/engine-block.stl'%d);print(d,'taken away mm3',round(x),'pieces',len(p),len(t.faces),'->',len(q.faces),q.is_watertight,round(t.volume/1e3),round(q.volume/1e3))
