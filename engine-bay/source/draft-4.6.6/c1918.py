import sys;sys.path[:0]=['work','project/w/s3']
import numpy as np
from p2884 import rod
from scipy.optimize import least_squares
import export_port as XP
EF,EP=XP.EF,XP.EP;F=lambda x,y:(x/.95,y/.95+500);C1=lambda x,y:(x+1250,y+500);E6=lambda x,y:C1(80+x/2,420+y/2)
K=[((175.4,EF,EP-17),F(1320,616)),((111.4,EF,EP-17),F(1150,533)),((111.4,EF,EP+17),F(1163,438)),((143.4,EF,225.3),F(1226,604)),((84.4,EF,EP-17),F(1082,502)),((20.4,EF,EP+17),F(940,337)),((20.4,EF,EP-17),F(932,426)),
 ((-6.6,EF,EP+17),F(880,307)),((-70.6,EF,EP+17),F(740,236)),((-70.6,EF,EP-17),F(737,330)),((-97.6,EF,EP+17),F(685,214)),((-97.6,EF,EP-17),F(683,303)),((-129.6,EF,225.3),F(620,302)),((-279.6,EF,EP+17),F(352,62)),((-279.6,EF,EP-17),F(357,145)),((-311.6,EF,225.3),F(308,147)),
 ((243.6,-130,212.8),E6(550,665)),((145,-112,308.1),F(1212,405))]
K=[k for k in K if k[0][1]!=-130];X=np.array([k[0] for k in K],float);Y=np.array([k[1] for k in K],float)
def proj(p,X):
    V=np.atleast_2d(np.array(X,float))@rod(p[1:4]).T+p[4:7];f=p[0]*1000;return np.c_[f*V[:,0]/V[:,2]+p[7],f*V[:,1]/V[:,2]+p[8]]
def res(p):return np.r_[((proj(p,X)-Y)/3).ravel(),(p[7]-1204)/60,(p[8]-1047)/60,(p[0]-2.3)/.5]
def ray(p,x,y):
    R=rod(p[1:4]);d=R.T@np.array([(x-p[7])/(p[0]*1000),(y-p[8])/(p[0]*1000),1]);return -R.T@p[4:7],d/np.linalg.norm(d)
def on(p,xy,ax,v):C,d=ray(p,*xy);return (C+d*(v-C[ax])/d[ax]).round(1)
if __name__=='__main__':
    import cv2
    best=None
    for az in(20,40,60):
        for el in(15,30,45):
            # camera at exhaust side front, above
            d=np.array([np.sin(np.radians(az))*np.cos(np.radians(el)),-np.cos(np.radians(az))*np.cos(np.radians(el)),np.sin(np.radians(el))]);c=np.array([100,-80,250.])+d*900
            z=-d;x=np.cross(z,[0,0,1]);x/=np.linalg.norm(x);y=np.cross(z,x);R=np.array([x,y,z]);r=cv2.Rodrigues(R)[0].ravel()
            s=least_squares(res,np.r_[2.3,r,-R@c,1204,1047],x_scale=[.1,.1,.1,.1,20,20,50,20,50],loss='soft_l1')
            if best is None or s.cost<best.cost:best=s
    p=best.x;print(round(best.cost,2),p.round(3));print((proj(p,X)-Y).round(1).tolist());R=rod(p[1:4]);print('cam',(-R.T@p[4:7]).round());np.save('work/c1918.npy',p)
    o=lambda n,xy,ax,v:print(n,[on(p,xy,ax,w).tolist() for w in v])
    o('cover bolt 166.8 top',F(1300,205),2,(372,378));o('bolt corner top',C1(440,378),2,(372,378));o('bolt -15',F(787,8),2,(372,378))
    o('rail corner low',C1(470,505),2,(343,351.4));o('rail low a',C1(350,480),2,(343,351.4));o('rail jog',C1(170,345),2,(343,351.4))
    o('tens hex c',E6(135,905),1,(-165,-150,-140));o('hex flange',E6(265,760),1,(-130,-140))
    o('mach top',E6(480,590),1,(-130,));o('mach corner',E6(335,690),1,(-130,));o('tower rear low',E6(215,545),1,(-130,-110));o('tower rear up',E6(150,40),1,(-130,-120,-110))
    o('front edge up',E6(580,170),1,(-140,-135));o('front edge mid',E6(520,400),1,(-140,-135,-130))
    o('case flange corner',E6(480,1010),1,(-130,-120,-110))
