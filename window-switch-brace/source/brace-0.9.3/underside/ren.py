from lib import *
from PIL import Image,ImageDraw,ImageFont
import glob
FT=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in f and 'Sans' in f and 'Mono' not in f and 'Oblique' not in f];FN='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def shade(o,parts,c,Zt,light=(.35,-.5,-.79)):
    """draw solid parts over the photo; Zt = depth of the trim itself, so that it hides what lies behind it"""
    H,W=o.shape[:2];Z=Zt.copy();C=np.zeros((H,W,3),np.float32);M=np.zeros((H,W),bool);R=cv2.Rodrigues(c[:3])[0];L=np.array(light)/np.linalg.norm(light);L2=np.array([-.6,.2,-.77]);L2/=np.linalg.norm(L2)
    for m,col in parts:
        z,I=zid(m,c,W,H);u=(I>=0)&(z<Z);n=m.face_normals@R.T
        s=.30+.55*np.clip(n@L,0,1)+.30*np.clip(n@L2,0,1);C[u]=np.array(col,np.float32)*s[I[u]][:,None];Z[u]=z[u];M|=u
    # soft shading in corners from the depth picture
    zz=np.where(Z>1e8,np.nan,Z);f=np.where(np.isnan(zz),0,zz).astype(np.float32);w=(~np.isnan(zz)).astype(np.float32);ao=np.zeros((H,W),np.float32)
    for r in(9,25,55):
        b=cv2.GaussianBlur(f,(0,0),r)/np.maximum(cv2.GaussianBlur(w,(0,0),r),1e-3);ao+=np.clip((np.nan_to_num(zz)-b)/9,0,1)
    C*=(1-.45*np.clip(ao/2,0,1))[...,None]
    a=cv2.GaussianBlur(M.astype(np.float32),(0,0),.8)[...,None]
    # soft shadow on the photo around the part
    sh=cv2.GaussianBlur(M.astype(np.float32),(0,0),16);dark=(Zt<1e8)&~M;q=o.astype(np.float32);q*=np.where(dark,1-.55*np.clip(sh*1.3,0,1),1)[...,None]
    C=np.where(M[...,None],C,cv2.blur(C,(5,5))/np.maximum(cv2.blur(M.astype(np.float32),(5,5)),.05)[...,None])
    out=q*(1-a)+C*a
    out=np.clip(out,0,255).astype(np.uint8)
    for m,col in parts:
        X,t,sl,u=visedges(m,c,W,H,25,step=3,Z=Z,eps=.5)
        ov=out.copy()
        for (x,y),(aa,bb) in zip(u,t): cv2.line(ov,(int(round(x-1.7*aa)),int(round(y-1.7*bb))),(int(round(x+1.7*aa)),int(round(y+1.7*bb))),tuple(int(v*.32) for v in col),2,cv2.LINE_AA)
        out=cv2.addWeighted(ov,.6,out,.4,0)
    return out
ORG=(48,140,245);BLK=(58,54,50);YEL=(40,175,225);MET=(190,190,190);GLU=(230,190,40)
def label(img,lines,y=18,size=44,col=(255,255,255),bar=None):
    p=Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGB));d=ImageDraw.Draw(p);f=ImageFont.truetype(FN,size)
    for l in lines: d.text((24,y),l,font=f,fill=col);y+=int(size*1.3)
    return cv2.cvtColor(np.array(p),cv2.COLOR_RGB2BGR)
