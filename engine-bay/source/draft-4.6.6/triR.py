from mapR import *
import pairR as R
from scipy.spatial.transform import Rotation as Ro
x=np.load('xR.npy')
def ray(k,uv):
    Q=Ro.from_rotvec(x[k:k+3]).as_matrix();d=Q.T@np.array([(uv[0]-800)/(x[0]*1000),(uv[1]-450)/(x[0]*1000),1.]);return -Q.T@(x[k+3:k+6]*100),d/np.linalg.norm(d)
def two(a,b):
    o1,d1=ray(1,a);o2,d2=ray(7,b);A=np.c_[d1,-d2];s=np.linalg.lstsq(A,o2-o1,rcond=None)[0];p,q=o1+s[0]*d1,o2+s[1]*d2;return (p+q)/2,np.linalg.norm(p-q)
def onplane(k,uv,p,n): o,d=ray(k,uv);return o+d*((p-o)@n)/(d@n)
def sloc(X): D=X-SEAT;return np.array([D@fx,D@ox,D@N]).round(1)
if __name__=='__main__':
    print('axis fx',fx.round(3),'ox',ox.round(3))
    for n,a,b in(('M',(1003.6,106.4),(1183.6,150.5)),('rim low edge',(1003.6,212),(1186.8,167)),('rim low edge b',(985,211),(1205,167)),('rim outer edge',(1010,48),(1190,58)),('rim rear',(938,120),(1268,135)),('rim corner low rear',(950,190),(1255,160)),('front corner (A 1200,120)',(1205,125),(1003,100)),('beam front at y',(1209,260),(1003,200)),('tab',(1241.8,345),(950.5,341.4)),('stub A1196',(1195.5,150.5),(1022,100))):
        X,e=two(a,b);print(n,X.round(1),'gap',e.round(1),'rel seat (f,o,n)',sloc(X))
    for h in(20,26,30,36):
        pl=SEAT+N*h;print('B rim at height',h,[sloc(onplane(7,uv,pl,N))[:2].tolist() for uv in((1190,58),(1190,167),(1268,130),(1003,120),(1118,120))])
    print('A plate at 0',[sloc(onplane(1,uv,SEAT,N))[:2].tolist() for uv in((1010,48),(1010,155),(944,110),(1085,100),(1092,100),(1205,140))])
    print('beam in A at plane z of bottom',[onplane(1,uv,np.array([0,0,z]),np.array([0,0,1.])).round(1).tolist() for uv,z in(((1085,260),25),((1207,260),25),((1215,400),20),((1085,400),20))])
    print('beam in B top',[onplane(7,uv,np.array([0,0,z]),np.array([0,0,1.])).round(1).tolist() for uv,z in(((1006,250),65),((1138,300),60),((1142,400),55),((1005,400),55))])
