import re
src=open('prof.py').read().replace('range(0,120,2)','range(0,2,2)'); 
import io,contextlib
exec(src.split('for g,web in')[0])
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from skin import E,N
SC=.68; 
W=np.array([S[si[('R',k)]] for k in ['h1','h2','h3','h4','w','n']]); wc=c['R_web'][10:235:12]; Q=np.r_[W,wc]; A=np.c_[Q[:,0],Q[:,1],np.ones(len(Q))]; co=np.linalg.lstsq(A,Q[:,2],rcond=None)[0]
n=np.r_[co[:2],-1]; n/=np.linalg.norm(n); ex=np.array([1,0,co[0]]); ex/=np.linalg.norm(ex); ey=np.cross(n,ex); ey*=np.sign(ey[1]); fl=lambda p:np.c_[p@ex,p@ey]
fold=np.array([(-124,33),(-103,88),(-79,135),(-42,176),(12,214),(72,240),(142,258),(209,259)],float); crest=fl(c['R_crest'])[8::12]
Ex=np.r_[E+3*N,[[847,400],[851,430],[854,460],[857,490]]]; f=np.linspace(0,len(Ex)-1,3000); T_=cKDTree(np.array([np.interp(f,np.arange(len(Ex)),Ex[:,i]) for i in(0,1)]).T)
def M2(p,C): a=p[0]; R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); return (C*[-1,-1]*SC)@R.T+p[1:]
o=least_squares(lambda p:np.r_[T_.query(M2(p,fold))[0],.3*T_.query(M2(p,crest))[0],p[0]*30],[0,760,370]); p=o.x; print('rot',np.degrees(p[0]),p[1:],'fold err',T_.query(M2(p,fold))[0].round(1))
out={k:M2(p,fl(c['R_'+k])) for k in('crest','rim','web')}; out['holes']=M2(p,fl(np.array([S[si[('R',k)]] for k in('h1','h2','h3','h4','n','t','w')])))
print({k:v[::20].round().astype(int).tolist() for k,v in out.items() if k!='holes'}); print('holes',out['holes'].round())
np.savez('placed.npz',**out,fold=M2(p,fold))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fg,ax=plt.subplots(figsize=(9,12)); ax.plot(*Ex.T,'k',lw=2); 
for k,cl in(('crest','r'),('rim','c'),('web','g')): ax.plot(*out[k].T,cl)
ax.plot(*out['holes'].T,'bo'); ax.plot(*np.load('placed.npz')['fold'].T,'m.-'); ax.axvspan(624,868,alpha=.08); ax.set_aspect('equal'); ax.grid(); fg.savefig('placed.png',dpi=70)
