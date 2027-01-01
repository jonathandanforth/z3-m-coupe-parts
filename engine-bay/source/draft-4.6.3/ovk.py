"""ovk.py A|B|C out x0 y0 w h scale part:color ... [side]: photo with model edges, lens distortion included"""
import sys;sys.path[:0]=['work','project/w/s3']
import numpy as np,cv2,glob,ov
from ovc import g
from c1918 import rod
import vm
c,out=sys.argv[1:3];x,y,w,h=map(int,sys.argv[3:7]);S=float(sys.argv[7]);W,H=int(w*S),int(h*S);k={'A':'1913','B':'1917','C':'1918','E':'2905','F':'1915'}[c]
img=cv2.imread(glob.glob('work/refx/img_%s*'%k)[0]);b=cv2.resize(img[y:y+h,x:x+w],(W,H),interpolation=cv2.INTER_AREA if S<1 else cv2.INTER_CUBIC)
import cams
if c in cams.NV:q_=cams.NV[c];vm.V[c]=np.r_[q_[0][:7],q_[1]/2,q_[2]/2];vm.KK[c]=q_[0][7]
p=vm.V[c];R=rod(p[1:4]);T=p[4:7]
def warp(m):
    m=m.copy();q=np.array(m.vertices)@R.T+T;r=1+vm.KK[c]*((q[:,0]/q[:,2])**2+(q[:,1]/q[:,2])**2);q[:,0]*=r;q[:,1]*=r;m.vertices=(q-T)@R;return m
ms=[(warp(g(n.split(':')[0])),(n.split(':')+['#c6c9cc'])[1]) for n in sys.argv[8:] if n!='side']
L={'1918':[300,-500,600],'1913':[500,500,700],'1917':[-400,600,600],'2905':[-500,400,500],'1915':[-500,500,400]}[k]
r=ov.render(ms,p,W,H,'work/refx/_t%s.png'%c,off=(x,y),sc=S,light=np.array(L));e=ov.edges(r,b);cv2.imwrite(out,np.hstack([b,r,e]) if 'side' in sys.argv else e)
