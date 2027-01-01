"""ovq.py cam x0 y0 w h scale out part[:col].. [-- x-form json]: parts of d3 (car axes, bay heights) over a listing photo, left photo, middle present place, right moved"""
import sys;sys.path[:0]=['work','project/w/s3']
import numpy as np,cv2,json,trimesh,ov,os
from scipy.spatial.transform import Rotation as Ro
k=sys.argv[1];x0,y0,w,h=map(int,sys.argv[2:6]);S=float(sys.argv[6]);out=sys.argv[7];P=sys.argv[8:]
c=json.load(open('overlay-check/cameras/open-hood-nine.json'))[k];R=np.array(c['R']);C=np.array(c['C'])
p=np.r_[c['f']/1000,Ro.from_matrix(R).as_rotvec(),-R@C,c['cx'],c['cy']]
a=cv2.imread(f'work/refy/{k}.jpg');kd=c['k'];b=a[y0:y0+h,x0:x0+w];W,H=int(w*S),int(h*S);b=cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC)
from move5 import MV
I=[b]
for mv in(0,1):
    ms=[]
    for n in P:
        n,col=(n.split(':')+['#c6c9cc'])[:2];m=trimesh.load(f'project/w/d3/stl/{n}.stl');V=np.asarray(m.vertices)
        if mv:V=MV(n,V)
        ms.append((trimesh.Trimesh(V-[0,0,10],m.faces,process=False),col))
    Q=ov.render(ms,p,W,H,'work/_o5.png',off=(x0,y0),sc=S,light=np.array([0,-900,1200]));I.append(ov.edges(Q,b))
cv2.imwrite(out,np.hstack(I))
