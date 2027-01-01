"""line of the control unit box's rubber seal (middle of its round bead, master heights) from four photos"""
import sys;sys.path[:0]=['work/sfm','project/w/s2/t46']
import os;os.environ.setdefault('DISPLAY',':98')
from v9 import *
from scipy.optimize import least_squares
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d as g1
PH={'0698':[(301,595),(330,640),(347.7,630),(382,611),(417,593.5),(451.5,578),(486,564.6),(521,547),(555,524),(582,499),(605,476),(617,453)],
'0713':[(470,397),(406.5,447),(358,505),(397,503.5),(450.8,493.5),(500.8,483),(550.8,470),(600.8,458.5),(647,446),(666,427.7),(675.8,408.5)],
'0707':[(0,863),(125,861),(250,864),(375,866),(450,873),(509,887.5),(562,937.5),(600,994),(631,1056),(656,1125),(675,1187)],
'0718':[(476,410),(420,479),(367,554),(413.7,540.6),(482.5,528),(551,513.7),(620,495.6),(670,472.5),(688.7,447.5),(695,428.7)]}
R=8.
def old():
    v=trimesh.load('project/w/d3/stl/control-box-seal.stl').vertices-[0,0,10];o=[]
    for y in range(560,225,-12):
        q=v[(abs(v[:,1]-y)<6)&(v[:,0]<-650)]
        if len(q)>3:t=q[q[:,2]>q[:,2].max()-5];o.append(((t[:,0].min()+t[:,0].max())/2,y,q[:,2].max()-R))
    for x in list(range(-690,-590,14))+list(range(-560,-398,14)):
        q=v[(abs(v[:,0]-x)<7)&(v[:,1]<275)]
        if len(q)>3:t=q[q[:,2]>q[:,2].max()-5];o.append((x,(t[:,1].min()+t[:,1].max())/2,q[:,2].max()-R))
    for y in range(280,566,14):
        q=v[(abs(v[:,1]-y)<7)&(v[:,0]>-420)]
        if len(q)>3:t=q[q[:,2]>q[:,2].max()-5];o.append(((t[:,0].min()+t[:,0].max())/2,y,q[:,2].max()-R))
    return np.array(o,float)
S0=old();s0=np.r_[0,np.cumsum(np.linalg.norm(np.diff(S0,axis=0),axis=1))];s=np.linspace(0,s0[-1],260);S=np.c_[[np.interp(s,s0,S0[:,k]) for k in range(3)]].T
kn=np.linspace(0,s[-1],13)
def curve(q):return S+CubicSpline(kn,q.reshape(-1,3),bc_type='natural')(s)
def res(q):
    K=curve(q);o=[]
    for n,p in PH.items():
        L,_=pr(n,K);w=np.array(p,float);a,b=L[:-1],L[1:];d=b-a;t=np.clip(np.einsum('ikj,kj->ik',w[:,None]-a[None],d)/np.maximum((d*d).sum(1),1e-9),0,1);e=w[:,None]-a[None]-t[...,None]*d[None];D=np.linalg.norm(e,axis=-1);i=D.argmin(1);o.append(e[np.arange(len(w)),i])
    return o
def cost(q):Q=q.reshape(-1,3);return np.r_[np.concatenate(res(q)).ravel(),np.diff(Q,2,axis=0).ravel()*.12,(Q*.05).ravel()]
if __name__=='__main__':
    q=np.zeros(39);print('before px',[np.linalg.norm(e,axis=1).mean().round(1) for e in res(q)]);r=least_squares(cost,q,loss='soft_l1',f_scale=3.);q=r.x;print('after',[(np.linalg.norm(e,axis=1).mean().round(1),np.linalg.norm(e,axis=1).max().round(1)) for e in res(q)])
    for k,v in zip(kn,q.reshape(-1,3)):i=np.argmin(abs(s-k));print(S[i].round(0),v.round(1))
    np.savez('project/w/s2/t46/boxfit.npz',kn=kn,Q=q.reshape(-1,3),S=S,K=curve(q))
