import cv2,numpy as np,sys,json
U='private/'; F=dict(side='734a9532-20261230_010209',front='7c879892-20261230_010227',below='d6b1aed2-20261230_010244',sock='8d1832d9-20261230_010302',top='821b95d2-20261230_010328')
D=cv2.aruco.ArucoDetector(cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50),cv2.aruco.DetectorParameters())
# sheet mm: x right 0..250, y up 0..180. corners of marker in order TL,TR,BR,BL of the marker as printed
def mk(i): 
    x0={0:4,1:228,2:228,3:4}[i]; yt={0:176,1:176,2:22,3:22}[i]; return np.array([(x0,yt),(x0+18,yt),(x0+18,yt-18),(x0,yt-18)],float)
for n,f in F.items():
    im=cv2.imread(U+f+'.jpeg'); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); c,ids,_=D.detectMarkers(g); print(n,None if ids is None else ids.ravel().tolist(),[q[0].round(0).tolist() for q in c] if ids is not None and len(ids)<2 else '')
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
# a camera per photo, one focal length: x = f * R (P - C); sheet frame X right, Y up, Z toward the camera
def det(n):
    im=cv2.imread(U+F[n]+'.jpeg'); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); p=cv2.aruco.DetectorParameters(); p.cornerRefinementMethod=cv2.aruco.CORNER_REFINE_SUBPIX; d=cv2.aruco.ArucoDetector(cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50),p); c,i,_=d.detectMarkers(g); return {int(a):q[0] for a,q in zip(i.ravel(),c)}
cx,cy=1288.,1024.
def pose(P,B,f):
    K=np.array([[f,0,cx],[0,f,cy],[0,0,1]]); _,r,t=cv2.solvePnP(P,B,K,None); return r.ravel(),t.ravel()
def proj(q,f,P,k1=0.):
    X=Ro.from_rotvec(q[:3]).apply(P)+q[3:6]; a=X[:,:2]/X[:,2:]; a=a*(1+k1*(a**2).sum(1,keepdims=True)); return a*f+[cx,cy]
def joint(names,extra={},f0=1950.,sf=120.,k=True):
    D_={}
    for n in names:
        m=det(n); e=np.array(extra.get(n,[]),float).reshape(-1,4); A=np.vstack([mk(i) for i in m]+[e[:,:2]]); B=np.vstack([m[i] for i in m]+[e[:,2:]]); D_[n]=(np.c_[A,np.zeros(len(A))],B)
    x0=[f0,0.]+[v for n in names for v in np.r_[pose(*D_[n],f0)]]
    def res(x): return np.r_[[(x[0]-f0)/sf,x[1]/.03],np.concatenate([(proj(x[2+6*i:8+6*i],x[0],D_[n][0],x[1] if k else 0)-D_[n][1]).ravel() for i,n in enumerate(names)])]
    s=least_squares(res,x0,x_scale=[50,.02]+([.01]*3+[2]*3)*len(names),loss='soft_l1',f_scale=2.); x=s.x; o={}
    for i,n in enumerate(names):
        q=x[2+6*i:8+6*i]; C=-Ro.from_rotvec(q[:3]).inv().apply(q[3:6]); r=proj(q,x[0],D_[n][0],x[1])-D_[n][1]; o[n]=dict(q=q,C=C,f=x[0],k1=x[1],rms=np.sqrt((r**2).mean()))
    return o
if __name__=='__main__':
    for f0,sf in((1950,1e4),(1950,120.),(1800,20.),(2100,20.)):
        o=joint(['front','below'],f0=f0,sf=sf); print(f0,sf,{n:(round(v['f']),round(v['k1'],3),v['C'].round(1).tolist(),round(v['rms'],2)) for n,v in o.items()})
