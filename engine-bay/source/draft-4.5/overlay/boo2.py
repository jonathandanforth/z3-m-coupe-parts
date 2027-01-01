from boo import *
RP=lambda x,y:(x/7+650,y/7+120);TP=lambda x,y:(x/4+1480,y/4+180);HP=lambda x,y:(x/6+1160,y/6+985)
OR=np.array((12.,3,0))
face=[(R,RP(*p),1) for p in((858,1235),(1045,1225),(955,1145),(945,1312))]+[(T,TP(*p),0) for p in((685,980),(838,940),(770,903),(745,1015))]+[(H,HP(*p),0) for p in((905,960),(1058,950),(985,893))]
bolt=[(R,RP(655,1100),1),(T,TP(512,815),0),(H,HP(725,955),0)]
def pl(c,p,o,C,n):
    e,d=ray(c,p);e=e+OR*o;return e+d*((C-e)@n)/(d@n),abs(d@n)**.5
def res2(q,full=False):
    E,t,a,re,L,r,phi,rb,Lf=q[:3],q[3],q[4],q[5],q[6],q[7],q[8],q[9],q[10];n=ax(t,a);o=[]
    for c,p,k in face:X,w=pl(c,p,k,E,n);o.append((np.linalg.norm(X-E)-re)*w)
    C=E-n*L
    for k,c,p,off in rays:
        X,w=pl(c,p,off[0]>0,C,n);o.append((np.linalg.norm(X-C)-r)*w*.5)
    u=np.cross([0,0,1.],n);u/=np.linalg.norm(u);v=np.cross(n,u);B=E-n*Lf+rb*(np.cos(phi)*u+np.sin(phi)*v)
    for c,p,k in bolt:
        e,d=ray(c,p);e=e+OR*k;o+=list(np.cross(B-e,d))
    o=np.array(o)
    return o if full else np.r_[o,(rb-37)/2,(Lf-118)/3,(L-165)/8,(a-6)/4,(re-19)/3]
if __name__=='__main__':
    print()
    for p0 in(-1.,-2.,2.):
        s=least_squares(res2,[380,350,690,15,6,19,165,125,p0,37,118],loss='soft_l1',f_scale=3);print(s.cost.round(1),s.x.round(1),'phi',np.degrees(s.x[8]).round());print(res2(s.x,True).round(1))
    for t in(0,5,10,15,20,25):
        best=min((least_squares(lambda q:res2(np.r_[q[:3],t,q[3:]]),[380,350,690,6,19,165,125,p0,37,118],loss='soft_l1',f_scale=3) for p0 in(-1.,-2.,2.)),key=lambda s:s.cost);print(t,best.cost.round(1),best.x.round(1))
