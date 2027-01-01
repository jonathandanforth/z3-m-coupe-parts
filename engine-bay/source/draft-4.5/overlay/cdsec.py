import sys;sys.path.insert(0,'project/w/s2')
import numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
import persp,trimesh
m=persp.scanmesh('project/w/s2/car3.npz',True);S=trimesh.Trimesh(np.asarray(m.points),np.asarray(m.faces).reshape(-1,4)[:,1:],process=False)
T=S.triangles
def scansec(x,ax=0):
    d=T[:,:,ax]-x;k=(d.min(1)<0)&(d.max(1)>0);o=[]
    for t,e in zip(T[k],d[k]):
        p=[]
        for i,j in((0,1),(1,2),(2,0)):
            if e[i]*e[j]<0:p.append(t[i]+(t[j]-t[i])*e[i]/(e[i]-e[j]))
        if len(p)==2:o.append(p)
    return np.array(o)
def go(names,xs,box,out,d='project/w/d3/stl/',rows=3,ax=0,over={}):
    ms={n:trimesh.load(over.get(n,d+n+'.stl')) for n in names};fig,A=plt.subplots(rows,-(-len(xs)//rows),figsize=(20,4.4*rows));u,w=[(1,2),(0,2),(0,1)][ax]
    for a,x in zip(np.ravel(A),xs):
        for s in scansec(x,ax):a.plot(s[:,u],s[:,w],'k-',lw=1.2)
        for n,q in ms.items():
            nn=[0,0,0];nn[ax]=1;oo=[0,0,0];oo[ax]=x;q=q.section(plane_origin=oo,plane_normal=nn)
            if q:
                for e in q.discrete:a.plot(e[:,u],e[:,w],'r-',lw=.7)
        a.set_xlim(box[0],box[1]);a.set_ylim(box[2],box[3]);a.set_aspect('equal');a.grid(alpha=.4);a.set_title(x)
    plt.tight_layout();plt.savefig(out,dpi=70)
if __name__=='__main__':go(('cable-duct','cable-duct-lid','duct-strap-right','duct-strap-left'),(-222,-207,-190,-160,-127,-100,-40,0,30,60,111,140),(320,470,730,850),'work/web/cdsec.png')
