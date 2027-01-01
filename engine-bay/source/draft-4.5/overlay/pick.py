import sys;sys.path.insert(0,'work')
from dq import *
import trimesh,glob,os
def hit(uv,pat='*',k=6):
    d=ray(uv)[0];o=[]
    for f in glob.glob('project/w/d3/stl/'+pat+'.stl'):
        m=trimesh.load(f);b=m.bounds
        # slab test
        t1=(b[0]-C)/d;t2=(b[1]-C)/d;a=np.minimum(t1,t2).max();e=np.maximum(t1,t2).min()
        if a>e or e<0:continue
        T=m.triangles;e1=T[:,1]-T[:,0];e2=T[:,2]-T[:,0];p=np.cross(d,e2);det=(e1*p).sum(1);det[abs(det)<1e-9]=np.nan;s=C-T[:,0];u=(s*p).sum(1)/det;q=np.cross(s,e1);v=(q@d)/det;t=(e2*q).sum(1)/det;w=(u>=0)&(v>=0)&(u+v<=1)&(t>0)
        if w.any():o.append((t[w].min(),os.path.basename(f)[:-4]))
    return sorted(o)[:k]
def box(px,py,x0=1700,y0=240,s=1.9,D=1.545):return (x0+px*D/s,y0+py*D/s)
if __name__=='__main__':
    for n,p in dict(pipe=box(760,460),cone=box(630,1720-1336),yel=box(700,200)).items():print(n,p,[(round(a),b,(C+a*ray(p)[0]).round(0).tolist()) for a,b in hit(p)])
