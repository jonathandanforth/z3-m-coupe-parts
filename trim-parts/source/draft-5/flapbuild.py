import sys,numpy as np, cells, flapsurf as F
V=[-1,0,1,2,3,4,5,6]; T=[0,1,2,3,4]; D=[-4.,0.,F.TP,F.TB]; NV=[4,12,110,34,22,10,5]; NT=[34,46,12,4]
def P(v,t,d,_): return F.P(v,t,d)
def cellset(which):
    o=set()
    for i in range(7):
        for j in range(4):
            if which=='insert':
                if 1<=i<=5 and j<=2: o.add((i,j,1))
            else:
                o.add((i,j,2))
                if i==0 or (i<=2 and j==3): o.add((i,j,1))
                if i<=1 or (i==2 and j>=2): o.add((i,j,0))
    return o
DC=[-4.,-.15,F.TP+.3,F.TB]     # the carpet's glue faces stand .15 to .3 mm off the molding, so the two never share space
def make(which): return cells.build(P,cellset(which),V,T,DC if which=='carpet' else D,NV,NT)
if __name__=='__main__':
    import time,cadquery as cq,trimesh
    # does any offset layer fold over itself?
    for d in(-4,0,2.3,6.3):
        for i in range(7):
            v=np.linspace(V[i]+1e-6,V[i+1]-1e-6,NV[i]*2); 
            for j in range(4):
                t=np.linspace(j,j+1,NT[j]*2); A,B=np.meshgrid(v,t,indexing='ij'); X=F.P(A,B,np.full(A.shape,float(d))); F.SO[0]=float(d>3); N=F.nrm(A,F.Wt(A,B)); F.SO[0]=0.; a=np.diff(X,axis=0)[:,:-1]; b=np.diff(X,axis=1)[:-1]; c=(np.cross(a,b)*N[:-1,:-1]).sum(-1)
                if c.min()<=0: k=np.unravel_index(c.argmin(),c.shape); print('fold d',d,'cell',i,j,'n',(c<=0).sum(),X[k].round(1))
    if len(sys.argv)>1: sys.exit()
    v=np.linspace(0,5.9,400); t=np.linspace(0,2.99,300); A,B=np.meshgrid(v,t); g=np.linalg.norm(F.P(A,B,np.full(A.shape,6.3))-F.P(A,B,np.full(A.shape,2.3)),axis=-1); print('carpet thickness',g.min().round(2),g.max().round(2))
    for w in('insert','carpet'):
        t=time.time(); s=make(w); cq.exporters.export(cq.Workplane(s),f'work/{w}.step'); cq.exporters.export(cq.Workplane(s),f'work/{w}.stl',tolerance=.05,angularTolerance=.12); m=trimesh.load(f'work/{w}.stl'); print(w,'valid',s.isValid(),'faces',len(s.Faces()),'vol',round(s.Volume()/1000,1),'wt',m.is_watertight,len(m.faces),m.bounds.round(1).tolist(),round(time.time()-t,1),'s')
