import cv2,numpy as np
from fit import T,L,ray,k
im=T[0]
S=[('6a',(953,828),(864,782)),('6b',(474,1233),(418,1150)),('6c',(915,612),(886,530)),('10',(550,930),(447,865)),('9',(603,1455),(577,1357)),('13',(818,1283),(757,1256)),('14h',(523,1312),(478,1314)),('14g',(1036,1150),(990,1133)),('2',(832,869),(757,868)),('2b',(265,1010),(225,1062))]
o=[]
for n,h,t in S:
    h,t=np.array(h)*k,np.array(t)*k;d=(h-t);l=np.linalg.norm(d);d/=l;q=np.array([-d[1],d[0]])
    # paper scale here: px per mm
    a=ray(T,h/k,0);b=ray(T,t/k,0);s=l/np.linalg.norm(a-b);z=40/s   # 40 px per mm
    c=t-d*2*s-q*6.5*s;M=np.float32([[d[0]/s*40,d[1]/s*40,0],[q[0]/s*40,q[1]/s*40,0]]);M[:,2]=-M[:,:2]@c
    r=cv2.warpAffine(im,M,(1080,520),flags=cv2.INTER_CUBIC)
    for i in range(28):cv2.line(r,(i*40,0),(i*40,14 if i%5 else 28),(0,0,255),2)
    for i in range(14):cv2.line(r,(0,i*40),(14 if i%5 else 28,i*40),(0,0,255),2)
    cv2.putText(r,n,(40,70),0,1.3,(255,0,255),3);o.append(r)
cv2.imwrite('st.png',np.vstack([np.hstack(o[i:i+2]) for i in range(0,10,2)]))
