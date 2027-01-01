import sys;sys.path[:0]=['work','project/w/cad3/sheets']
import numpy as np,pickle
from scipy.interpolate import splprep,splev
from scipy.ndimage import map_coordinates as mc
from ef2 import W,Fw
lo,h,nn,D=pickle.load(open('work/free2.pkl','rb'));D=D.copy()
unit=lambda v:np.array(v,float)/np.linalg.norm(v)
C=np.ravel(W(162.,114.,201.));n=unit(np.array((30,-108,526.))-C);n=unit(n-Fw*(n@Fw));E=C+n*40
def curve(K,sm=60.):
    P=np.array([(-296,-284,465.6),(-296,-283.4,456),(-296,-283,445)]+K+[E+n*22,E+n*11,E],float);w=np.ones(len(P));w[:3]=8;w[-3:]=8
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];t,_=splprep(P.T,u=d,w=w,s=sm,k=3);x=np.linspace(0,d[-1],320);return np.array(splev(x,t)).T
def rep(c):
    a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];k=np.linalg.norm(np.gradient(np.gradient(c,a,axis=0),a,axis=0),axis=1);v=mc(D,((c-lo)/h).T,order=1)
    print('length',a[-1].round(),'tightest',(1/k[4:-4].max()).round(1),c[4+k[4:-4].argmax()].round());j=np.where(v<18)[0];print('tight room',[(c[i].round().tolist(),v[i].round(1)) for i in j[::6]])
K=[(-291,-277,425),(-270,-259,415),(-237,-246,427),(-190,-246,436),(-117,-250,436),(-69,-256,436),(-21,-275,437),(24,-277,436),(62,-252,434),(81,-205,434),(90,-160,460),(70,-134,497)]
if __name__=='__main__':
    for sm in(30,150,400):
        c=curve(K,sm);print('--',sm);rep(c)
