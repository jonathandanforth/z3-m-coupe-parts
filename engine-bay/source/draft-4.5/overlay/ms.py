import numpy as np,trimesh
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
z=np.load('project/w/s2/car3e.npz');v=z['v'].copy();k=(v[z['f']].mean(1));f=z['f'][(k[:,0]>-60)&(k[:,0]<290)&(k[:,1]>-200)&(k[:,1]<460)&(k[:,2]>560)&(k[:,2]<900)]
v[:,2]+=.0396*(v[:,1]-75);S=trimesh.Trimesh(v,f,process=False)
m=trimesh.load('project/w/d3/stl/intake-manifold.stl');w=np.asarray(m.vertices).copy();w[:,2]+=.0396*(w[:,1]-75);m=trimesh.Trimesh(w,m.faces,process=False)
def go(out,ax,vals,rng,cols,fs):
    n=np.eye(3)[ax];o=[i for i in range(3) if i!=ax];r=(len(vals)+cols-1)//cols;F,A=plt.subplots(r,cols,figsize=(cols*fs[0],r*fs[1]));A=np.atleast_1d(A).ravel()
    for a,q in zip(A,vals):
        for M,c,l in((S,'k',1.7),(m,'C0',.8)):
            for s in trimesh.intersections.mesh_plane(M,n,n*q):a.plot(s[:,o[0]],s[:,o[1]],c=c,lw=l)
        a.set_xlim(*rng[0]);a.set_ylim(*rng[1]);a.set_aspect('equal');a.set_title('xyz'[ax]+f'={q}');a.minorticks_on();a.grid(alpha=.4);a.grid(which='minor',alpha=.15)
    plt.tight_layout();plt.savefig(out,dpi=60);plt.close()
if __name__=='__main__':
    go('work/web/ms1.png',0,[10,35,60,90,120,145,160,175,190],((-150,400),(660,800)),1,(20,5.2))
    go('work/web/ms2.png',1,[-95,-45,0,42,85,130,172,215,260,295,330,370],((-40,240),(560,800)),4,(8,7))
