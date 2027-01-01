import pickle,numpy as np,cv2,json
from scipy.spatial.transform import Rotation as R
q=pickle.load(open('work/ov/bt_cam.pkl','rb')); M=R.from_rotvec(q[:3]).as_matrix(); t=q[15]; ns=np.array([0,np.cos(t),np.sin(t)]); vs=np.array([0,-np.sin(t),np.cos(t)]); o=np.array([0,1163.,543.]); k=q[9]/22.4
a=cv2.imread('work/ov/bt.png'); S=24
def rect(i,cx,cy,w,h,z=0,S=S):
    x,y=np.meshgrid((np.arange(int(w*S))+.5)/S-w/2+cx,h/2+cy-(np.arange(int(h*S))+.5)/S); x*=k;y*=k
    X=np.stack([q[7]+q[11]*i-x, o[1]+vs[1]*(q[8]+y)+ns[1]*z*k, o[2]+vs[2]*(q[8]+y)+ns[2]*z*k],-1)-q[3:6]; Y=X@M.T
    u=768+q[6]*Y[...,0]/Y[...,2]; v=1024+q[6]*Y[...,1]/Y[...,2]; return cv2.remap(a,u.astype('f4'),v.astype('f4'),cv2.INTER_CUBIC,borderValue=(255,0,255))
def grid(im,cx,cy,w,h,st=1,S=S):
    im=im.copy()
    for g in np.arange(np.ceil(cx-w/2),cx+w/2,st): cv2.line(im,(int((g-cx+w/2)*S),0),(int((g-cx+w/2)*S),9999),(255,200,0) if g else (0,0,255),1)
    for g in np.arange(np.ceil(cy-h/2),cy+h/2,st): cv2.line(im,(0,int((cy+h/2-g)*S)),(9999,int((cy+h/2-g)*S)),(255,200,0) if g else (0,0,255),1)
    return im
if __name__=='__main__':
    print('k',k)
    L=[grid(rect(i,0,0,26,46,0),0,0,26,46,2) for i in(0,1,2)]; cv2.imwrite('work/ov/bt_rect.png',np.hstack(L))
    L=[(0,0,8.6),(0,0,-8.6),(1,0,8.6),(1,0,-8.6)]; P=[grid(rect(i,cx,cy,12,12,2.6,60),cx,cy,12,12,1,60) for i,cx,cy in L]; cv2.imwrite('work/ov/bt_sym.png',np.vstack([np.hstack(P[:2]),np.hstack(P[2:])]))
