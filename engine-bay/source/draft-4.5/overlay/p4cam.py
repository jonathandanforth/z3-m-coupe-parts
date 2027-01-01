import sys;sys.path.insert(0,'/tmp')
from p4side import *
F_=1510.
def cx(p,o,x0):return x0+np.array(p)/1.95 if o==0 else x0+np.array(p)/1.95
# journal edges on the axis line, top and bottom silhouettes (photo turned, 2048 wide)
g0=lambda p:110+np.array(p,float)/1.95;h0=lambda p:970+np.array(p,float)/1.95;g1=lambda p:900+np.array(p,float)/1.95;h1=lambda p:1000+(np.array(p,float)-572)/1.95
EX=dict(j=[(g0((480,580))),(g0((966,1052))),(g0((1452,1540))),(g1((390,472))),(g1((868,955))),(g1((1347,1436)))],
        y=[(h0((112,252))),(h0((116,270))),(h0((115,272))),(h1((632,783))),(h1((640,797))),(h1((648,803)))])
IN=dict(j=[(g1((1310,1420))),(g1((815,900))),(g1((306,389))),(g0((1350,1435))),(g0((862,945))),(g0((380,457)))],
        y=[(h1((914,1081))),(h1((900,1062))),(h1((885,1053))),(h0((356,524))),(h0((358,508))),(h0((334,493)))])
def P(X):
    q=np.atleast_2d(X)@np.array([[F_,0,1024],[0,F_,768],[0,0,1.]]).T;return q[:,:2]/q[:,2:]
def fit(D,sg):
    U=np.array(B);js=np.array(D['j']);ys=np.array(D['y'])
    def f(p,full=0):
        o=p[:3]*np.array((1,1,1));d=np.array((-sg*1.,p[3],p[4]));d/=np.linalg.norm(d);r=[]
        for u,x,y in zip(U,js,ys):
            c=o+d*u;e=-c/np.linalg.norm(c);m=np.cross(d,e);m/=np.linalg.norm(m);e=e-d*(e@d);e/=np.linalg.norm(e);k=P([c-d*9.5+e*14,c+d*9.5+e*14,c+m*14,c-m*14]);
            r+=[(np.sort(k[:2,0]).mean()-np.mean(x))*1.,(abs(k[0,0]-k[1,0])-abs(x[1]-x[0]))*.3,np.sort(k[2:,1])[0]-y[0],np.sort(k[2:,1])[1]-y[1]]
        return np.array(r)
    s=least_squares(f,[0,100,560,0,0],x_scale=(100,100,100,.1,.1),loss='soft_l1',f_scale=2.);p=s.x;d=np.array((-sg,p[3],p[4]));d/=np.linalg.norm(d);return p[:3],d,f(p)
if __name__=='__main__':
    p,r,H,pr=solve(LOW,0);R,T,C,a,b=pose(H,F_)
    for n,D,sg in(('exhaust',EX,1),('intake',IN,-1)):
        o,d,r=fit(D,sg);print(n,o.round(1),d.round(3),'left px med %.1f max %.1f'%(np.median(abs(r)),abs(r).max()))
        for u in(143.4,-84,-311.6):print('   carrier frame (u,v,depth)',(R.T@(o+d*u-T)).round(1))
    p2,r2,H2,pr=solve(TOP,1);R2,T2,C2,a,b=pose(H2,F_)
    # both soles in the frame of the low one
    print('top sole in low frame',[(R.T@(R2@np.array(x,float)+T2-T)).round(1).tolist() for x in((143,0,0),(-311,0,0),(143,29.7,0),(143,-29.7,0))],'normal',(R.T@R2[:,2]).round(3))
