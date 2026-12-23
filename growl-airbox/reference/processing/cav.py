# air volume inside the box, by casting rays through tub+lid shells
import numpy as np,subprocess
g=5.;xs=np.arange(-104,116,g);ys=np.arange(-96,46,g);X,Y=[a.ravel() for a in np.meshgrid(xs,ys)]
def cast(z0,s):
    np.savetxt('/tmp/r.txt',np.c_[X,Y,np.full(len(X),z0),np.zeros((len(X),2)),np.full(len(X),s)],fmt='%.3f')
    subprocess.run(['/root/.cache/cad.RT695Q','/home/claude/cad-1df0/project','--probe','tub,lid:/tmp/r.txt'],capture_output=True)
    return open('/tmp/r.txt.out').read().splitlines()
a=cast(181,1);b=cast(177,-1);print(a[:2])
f=lambda L:np.array([float(q.split()[0]) for q in L if not q.startswith('#')])
u,d=f(a),f(b);inn=(u>2)&(u<130);v=((u+3)[inn].sum()+np.where(d[inn]<200,d[inn]+1,0).sum())*g*g;print('gross L',v/1e6,inn.sum(),np.median(u[inn]),np.median(d[inn]))
