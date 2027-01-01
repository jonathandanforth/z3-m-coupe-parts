import numpy as np
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
z=np.load('T.npz')
def sl(T,ax,val):
  d=T[:,:,ax]-val;m=(d.min(1)<0)&(d.max(1)>0);seg=[]
  for t,e in zip(T[m],d[m]):
    p=[]
    for i,j in ((0,1),(1,2),(2,0)):
      if e[i]*e[j]<0: p.append(t[i]+(t[j]-t[i])*e[i]/(e[i]-e[j]))
    if len(p)==2: seg.append(p)
  return np.array(seg)
from matplotlib.collections import LineCollection as LC
def page(items,fn,extra=None):
  fig,ax=plt.subplots(5,2,figsize=(26,30))
  for a,(k,v) in zip(ax.ravel(),items):
    for T,c in ((z['Tb'],'b'),(z['Ta'],'r'),(np.load('Tc.npy'),'g'),(__import__('trimesh').load('body1.stl').triangles,'k')):
      s=sl(T,k,v);
      if len(s): a.add_collection(LC(s[:,:,[1-k,2]],colors=c,linewidths=1))
    if extra: extra(a,k,v)
    a.set_title(('u=' if k==0 else 'v=')+str(v));a.set_xlim((-60,80) if k==1 else (-45,45));a.set_ylim(-26,44);a.set_aspect('equal');a.grid(alpha=.5);a.set_xticks(range(-60,81,5) if k==1 else range(-45,46,5));a.set_yticks(range(-25,45,5))
  plt.tight_layout();plt.savefig(fn,dpi=52);plt.close()
V=[(1,v) for v in (27,22,16,11,8,4,0,-6,-12,-20)];Us=[(0,u) for u in (-45,-35,-25,-10,-1.5,10,20,30,45,60)]
if __name__=='__main__': page(V,'secv.png');page(Us,'secu.png')
