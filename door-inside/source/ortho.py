src=open('fit2.py').read().split("a0=np.load")[0]; exec(src)
z=np.load('cam2.npz')
ra=lambda p:np.r_[cv(p,fr,top),cv(p,bot,rgt),(pj(p,np.array([(773,825,300),(776,1847,300)]))-np.array([(1353,293),(1149,1557)])*K).ravel()]
s=least_squares(lambda q:ra(np.r_[q,1540]),z['a'][:6],x_scale=[.05]*3+[50]*3,loss='soft_l1',f_scale=5);a=np.r_[s.x,1540]
rb=lambda p:np.r_[cv(p,bot,bB,C2),cv(p,rear,rB,C2),(pj(p,[(776,1847,300)],C2)-np.array([(310,1191)])*K).ravel(),(pj(p,[(773,825,300)],C2)-np.array([(1866,1123)])*K).ravel()]
q0=z['b'][:6].copy(); q0[5]*=1800/z['b'][6]
s=least_squares(lambda q:rb(np.r_[q,1800]),q0,x_scale=[.05]*3+[50]*3,loss='soft_l1',f_scale=5);b=np.r_[s.x,1800]
np.savez('cams.npz',a=a,b=b)
S=1.6
def orth(im,p,c,X,y0=790,y1=1970,z0=280,z1=830,grid=50):
    W=int((y1-y0)*S);H=int((z1-z0)*S);u,v=np.meshgrid(np.arange(W),np.arange(H));Y=y1-u/S;Z=z1-v/S
    q=pj(p,np.c_[np.full(u.size,X),Y.ravel(),Z.ravel()],c).astype(np.float32);o=cv2.remap(im,q[:,0].reshape(H,W),q[:,1].reshape(H,W),cv2.INTER_CUBIC)
    o=np.clip(o.astype(float)*1.25+12,0,255).astype(np.uint8)
    for y in range(y0+(-y0)%grid,y1,grid): x=int((y1-y)*S);cv2.line(o,(x,0),(x,H),(0,200,255) if y%100==0 else (90,110,0),1); y%100==0 and cv2.putText(o,str(y),(x+2,12),0,.42,(0,255,255),1)
    for zz in range(z0+(-z0)%grid,z1,grid): yy=int((z1-zz)*S);cv2.line(o,(0,yy),(W,yy),(0,200,255) if zz%100==0 else (90,110,0),1); cv2.putText(o,str(zz),(2,yy-2),0,.42,(0,255,255),1)
    return o
if __name__=='__main__':
    P=cv2.imread('photo.png');Q=cv2.imread('IMG_0428-27775.jpg')
    cv2.imwrite('oA706.png',orth(P,a,(768,1024),706)); cv2.imwrite('oA765.png',orth(P,a,(768,1024),765)); cv2.imwrite('oB700.png',orth(Q,b,C2,700))
