from cams import *
from PIL import Image,ImageDraw
def H(n): m=det(n); A=np.vstack([mk(i) for i in m]); B=np.vstack([m[i] for i in m]); h,_=cv2.findHomography(A.astype(np.float32),B.astype(np.float32)); return h
def rect(n,x0,y0,x1,y1,k,out,rot=0,extra=None):
    h=H(n) if extra is None else extra; T=np.array([[1/k,0,x0],[0,-1/k,y1],[0,0,1]]); im=cv2.imread(U+F[n]+'.jpeg'); W,Hh=int((x1-x0)*k),int((y1-y0)*k); o=cv2.warpPerspective(im,h@T,(W,Hh),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP); cv2.imwrite(out,o); return o
if __name__=='__main__':
    print({i:q.round(0).tolist() for i,q in det('side').items()})
    rect('front',60,45,150,150,16,'r_front.png'); rect('below',90,50,155,125,20,'r_below.png');
