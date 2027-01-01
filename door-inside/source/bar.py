import sys;sys.argv=['x'];sys.path[:0]=['work/w']
from hp import *
from scipy.optimize import least_squares as LS
d=lambda *q:np.array([(x/3.6+1040,y/3.6+540) for x,y in q])
p0=z['h']; pr=lambda p,P:pj(p,P,CC['h'])
yn=874.;F=775.8
C3=np.array([(F,887.6,390.5),(F,887.6,456),(F,858.5,390.5),(765.6,yn,406),(765.6,yn,440),(768.4,yn,406),(768.4,yn,440),(782.3,858.5,390.5)],float)
U=d((203,725),(978,42),(572,1062),(591,675),(1045,260),(603,690),(1042,285),(650,1078)); sg=np.array([2,2,3,1.5,1.5,2.5,2.5,4])
def near(Q,q): 
    a,b=Q,np.roll(Q,-1,0); e=b-a; t=np.clip(((q[:,None]-a)*e).sum(2)/(e*e).sum(1),0,1); return np.hypot(*(a+t[...,None]*e-q[:,None]).transpose(2,0,1)).min(1)
T=np.linspace(0,2*np.pi,181)[:-1]; ring=lambda X,Y,r,zz:np.c_[X+r*np.cos(T),Y+r*np.sin(T),np.full(180,zz)]
bore=d((1073,605),(1130,560),(1313,740),(1280,798),(1225,625),(1165,735)); top=d((1400,265),(1450,262),(1520,290),(1600,370),(1645,470)); lo=d((1052,590),(1088,552)); 
def pose(yoff=0):
    f=lambda v:np.r_[((pr(p0+np.r_[v[:3]*.02,v[3:6]*10,v[6]*40],C3)-U)/sg[:,None]).ravel(),v[6]*.5,v[:6]*.02]
    s=LS(f,np.zeros(7)); return p0+np.r_[s.x[:3]*.02,s.x[3:6]*10,s.x[6]*40],s
p,s=pose(); print('pose change',np.degrees(s.x[:3]*.02).round(1),(s.x[3:6]*10).round(1),round(p[6]),'px err',(pr(p,C3)-U).round(1).tolist())
r=R.from_rotvec(p[:3]).inv(); cam=r.apply(-p[3:6])+[740,1385,560]; print('camera',cam.round(),'dist',np.linalg.norm(cam-[775,874,423]).round())
for rb in(4,4.5,5.05,5.5,6,6.5,7):
    def g(v): X,Y,zl,zh,ro=v; return np.r_[near(pr(p,ring(X,Y,rb,zl)),bore),near(pr(p,ring(X,Y,ro,zh)),top),near(pr(p,ring(X,Y,ro,zl)),lo)]
    b=min((LS(g,[x,846,410,433,9.3],x_scale=[5,5,5,5,1]) for x in(735,750,765,780)),key=lambda q:q.cost); print('bore r',rb,'X Y zl zh ro',b.x.round(1),'cost',round(b.cost,1),'max px',g(b.x).max().round(1))
print('---- original pose'); r=R.from_rotvec(p0[:3]).inv(); cam=r.apply(-p0[3:6])+[740,1385,560]; print('camera',cam.round(),np.linalg.norm(cam-[775,874,423]).round(),'f',p0[6].round(),'err',(pr(p0,C3)-U).round(1).tolist())
# nuisance: pose tied to the wider solution, plate may turn a little (the seat's lean) and shift
c0=np.array([775.8,873,423.])
def sol(sr,sx,seatrot):
    def parts(v): 
        Rr=R.from_rotvec(v[6:9]*.05).as_matrix(); return p0+np.r_[v[:3]*.01,v[3:6]*10,v[18]*40],lambda P:(P-c0)@Rr.T+c0+v[9:12]*3
    def g(v,full=0):
        q,M=parts(v); X,Y,zl,zh,ro,rb=v[12:18]*[10,10,10,10,1,1]+[750,846,410,433,9.3,5.05]
        e=(pr(q,M(C3))-U)/sg[:,None]
        o=np.r_[near(pr(q,M(ring(X,Y,rb,zl))),bore),near(pr(q,M(ring(X,Y,ro,zh))),top),near(pr(q,M(ring(X,Y,ro,zl))),lo)]
        if full: 
            A=M(np.array([[X,Y,zl],[X,Y,zh]])); return e*sg[:,None],o,(X,Y,zl,zh,ro,rb),A
        return np.r_[e.ravel(),o,v[:3]*.573/sr,v[3:6]*10/sx,v[6:9]*.05*57.3/seatrot,v[9:12]*3/3,(v[17])/.5,v[18]]
    b=LS(g,np.zeros(19)); e,o,x,A=g(b.x,1); J=np.linalg.pinv(b.jac.T@b.jac); sd=np.sqrt(np.diag(J))[12:18]*[10,10,10,10,1,1]
    print(f'pose {sr} deg {sx} mm, seat {seatrot} deg: cost {b.cost:.1f} X Y zl zh ro rb',np.round(x,1),'sd',sd.round(1),'plate px',np.abs(e).max().round(1),'barrel px',o.max().round(1),'seat turn',(b.x[6:9]*2.86).round(1),'car',A.round(1).tolist())
for a in((1,10,3),(1,10,10),(3,30,10),(10,100,1)): sol(*a)
