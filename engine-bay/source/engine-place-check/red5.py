import sys;sys.path[:0]=['work','project/w/s3']
import numpy as np,cv2,json,trimesh,ov
from scipy.spatial.transform import Rotation as Ro
from move5 import T
q=json.load(open('ub/cams.json'))['red'];p_=np.array(q['p']);R=Ro.from_rotvec(p_[:3]).as_matrix();C=p_[3:6]
p=np.r_[p_[6]/1000,p_[:3],-R@C,q['W']/2,q['H']/2]
I=cv2.imread('underbody/overlays-private/red-car-front-from-below.jpg')[:729];I=cv2.resize(I,(1468,714),interpolation=cv2.INTER_AREA)
x0,y0,w,h,S=*map(int,sys.argv[1:5]),float(sys.argv[5]);out=sys.argv[6];P=sys.argv[7:]
b=cv2.resize(I[y0-1:y0-1+h,x0:x0+w],None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC);b=(255*(b/255.)**.7).astype('u1');H,W=b.shape[:2];o=[b]
for mv in(0,1):
    ms=[]
    for n in P:
        n,col=(n.split(':')+['#c6c9cc'])[:2];m=trimesh.load(f'project/w/d3/stl/{n}.stl');V=np.asarray(m.vertices)
        if mv:V=T(V)
        ms.append((trimesh.Trimesh(V-[0,0,10],m.faces,process=False),col))
    r=ov.render(ms,p,W,H,'work/_r5.png',off=(x0,y0),sc=S,light=np.array([0,300,-600]));cv2.imwrite(f'work/_r5_{mv}.png',r);o.append(ov.edges(r,b))
cv2.imwrite(out,np.vstack(o))
def px(X):
    c=(np.atleast_2d(X)-C)@R.T;return p_[6]*c[:,:2]/c[:,2:]+[q['W']/2,q['H']/2]
if __name__=='__main__':
    for n in('oil-drain-plug','crank-pulley','oil-pan'):
        m=trimesh.load(f'project/w/d3/stl/{n}.stl');a=m.bounds.mean(0)[None];print(n,(px(a-[0,0,10])).round(0),'moves by',(px(T(a)-[0,0,10])-px(a-[0,0,10])).round(1),'px; mm/px',round(float(((a-[0,0,10]-C)@R.T)[0,2]/p_[6]),2))
