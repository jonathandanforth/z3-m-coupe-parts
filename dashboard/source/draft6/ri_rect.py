from ovl import *
import pickle,sys
sys.modules['__main__'].__dict__.setdefault('x',0)
C=pickle.load(open('work/ov/ba_final.pkl','rb'))[0]; OFF=np.array([0,26,-4.]); p=C['ri'].copy(); p[3:6]+=OFF
N=np.array([0,.972,.235]); 
def plane():
    from geo import C as _c
# local: u = image right (-X), v up, plane through dials
O=np.array([335.,1054.,813.]); TI=float(sys.argv[1]) if len(sys.argv)>1 else 0
n=np.array([0,np.cos(np.radians(TI)),np.sin(np.radians(TI))]); U=np.array([-1.,0,0]); V=np.cross(n,U); V*=np.sign(V[2])
S=5; W,H=400,170; x,y=np.meshgrid((np.arange(W*S)+.5)/S-W/2,H/2-(np.arange(H*S)+.5)/S); X=O+x[...,None]*U+y[...,None]*V
uv=proj(p,X.reshape(-1,3)).reshape(H*S,W*S,2).astype('f4'); a=cv2.imread('work/ov/riycz7.png'); r=cv2.remap(a,uv[...,0],uv[...,1],cv2.INTER_CUBIC,borderValue=(255,0,255))
cv2.imwrite('work/ov/ri_flat.png',r)
for g in range(-200,200,10): cv2.line(r,((g+W//2)*S,0),((g+W//2)*S,9999),(255,200,0) if g%50 else (0,0,255),1)
for g in range(-80,80,10): cv2.line(r,(0,(H//2-g)*S),(9999,(H//2-g)*S),(255,200,0) if g%50 else (0,0,255),1)
cv2.imwrite('work/ov/ri_rect.png',r)
