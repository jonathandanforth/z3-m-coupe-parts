# does the real post end up inside the cup, and the real rib inside the slot? outlines at the height of the post's end, the post's foot and the rib's lower edge
from ren import *
p=np.load('work/w/ov/sl6.npz')['p'];ng=15;K=['33414','33413','33405','33412'];sg={'33414':1,'33413':-1}
px,py=-.25,32.5;t=np.linspace(0,2*np.pi,90);O=[]
for k in('33414','33413'):
    S=4;i=K.index(k);s=sg[k];c=scam(p[ng+9*i:ng+9+9*i],S);im=cv2.imread(f'work/photos/{k}.jpg');v=cv2.resize((255*(im/255.)**.5).astype(np.uint8),None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    v=cv2.copyMakeBorder(v,400,400,400,400,cv2.BORDER_CONSTANT,value=(255,255,255));c[7]+=400;c[8]+=400
    P=lambda A:np.round(pr(c,np.array(A)*[s,1,1])[0]).astype(np.int32)
    cir=lambda r,z:[[px+r*np.cos(a),py+r*np.sin(a),z] for a in t]
    for A,col,w in((cir(4.8,-14.9),(0,140,255),5),(cir(3.4,-14.9),(0,200,0),3),(cir(6.5,-2.8),(255,120,0),4),([[-6,-31.1,-6.5],[-.5,-31.1,-6.5],[-.5,-24.1,-6.5],[-6,-24.1,-6.5]],(0,140,255),5)): cv2.polylines(v,[P(A)],True,col,w,cv2.LINE_AA)
    for ctr,r in(((px,py,-9),11),((-4,-28,-5),11)):
        x,y=pr(c,np.array([ctr])*[s,1,1])[0][0];d=np.linalg.norm(pr(c,(np.array([ctr])+[[r,0,0]])*[s,1,1])[0][0]-[x,y]);x0,y0=max(int(x-d),0),max(int(y-d),0);q=v[y0:int(y+d),x0:int(x+d)];O.append(cv2.resize(q,(700,700),interpolation=cv2.INTER_AREA));print(k,'px per mm',round(d/r,1))
cv2.imwrite('c3b.jpg',np.vstack([np.hstack(O[:2]),np.hstack(O[2:])]))
