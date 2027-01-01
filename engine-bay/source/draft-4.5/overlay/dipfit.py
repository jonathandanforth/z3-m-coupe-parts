from boo2 import *
OR2=np.array((12.,3,0));OT=np.array((-5.,-5,0))
pts=[(R,RP(*p),OR2) for p in((205,1265),(395,1215),(320,1175),(270,1320))]+[(T,TP(*p),OT) for p in((240,1120),(398,1085),(330,1055),(300,1150))]+[(H,HP(*p),OT*0) for p in((393,930),(567,930),(480,848),(480,1012))]
def f(q):
    C=q[:3];n=ax(q[3],q[4]);o=[]
    for c,p,off in pts:
        e,d=ray(c,p);e=e+off;X=e+d*((C-e)@n)/(d@n);o.append((np.linalg.norm(X-C)-q[5])*abs(d@n)**.5)
    return np.array(o)
for t0 in(-30,0,30,60):
    for a0 in(-40,0,40):
        s=least_squares(f,[242,271,769,t0,a0,18],loss='soft_l1',f_scale=3);print(t0,a0,s.cost.round(1),s.x.round(1),f(s.x).round(1))
