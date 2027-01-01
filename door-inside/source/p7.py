from pick import *
import shell as SH
from geo import L
fx=lambda y,z,d:691+float(L(z,y))+d
def on(k,L_,d):   # iterate on leaning plane; d=0 face, 18 recess
    out=[]
    for p in L_:
        z0=500.;y0=1300.
        for _ in range(6):
            q=plane(k,[p] if k=='a' else disp(k,[p]),[1,0,0],[fx(y0,z0,d),0,0])[0]; y0,z0=q[1],q[2]
        out.append((float(y0),float(z0)))
    return out
h=[(872,212),(738,175),(608,30),(538,55),(710,95)]
print('h face',on('h',h,0));print('h rec',on('h',h,18))
names=dict(tab0=(318,366),low1=(325,397),tab1=(955,354),low0=(998,385),tab2=(1562,392),ov1=(1907,220),ov2=(1972,122),ov3=(1820,50),small=(1678,236),air=(90,184),clip=(566,146),slotL=(672,100),slotR=(823,97),slotT=(745,88),slotB=(745,112),sq=(908,58),six=(1183,60),sq2=(728,62),bigfront=(1665,370),bigtop=(1300,205),bigtop2=(850,122),step=(625,130),step2=(600,180),lowstep=(490,185))
for n,p in names.items(): print(n,'rec',[round(v,1) for v in on('l',[p],18)[0]],'face',[round(v,1) for v in on('l',[p],0)[0]])
for n,g in SH.holes.items():
    c=g.centroid; b=g.bounds; print('model',n,round(c.x),round(c.y),'size',round(b[2]-b[0]),round(b[3]-b[1]))
A=lambda u,v:(560+u/2.2,240+v/2.2)
for X in(740,750,760): print('boot root',X,plane('a',[A(1062,300),A(1218,310),A(1140,300)],[1,0,0],[X,0,0]).tolist(),'flap',plane('a',[A(665,215),A(765,215),A(875,285),A(655,290),A(695,150)],[1,0,0],[X,0,0]).tolist())
print('clamp a',plane('a',[A(468,240),A(1280,238),A(1470,250),A(1365,290),A(500,268),A(1312,280),A(1428,283)],[1,0,0],[776,0,0]).tolist())
# hole in lower wall: plane slope
n=[.19,0,1.]; q=[768,0,322]
print('h2',plane('l',disp('l',[(50,850),(145,890),(80,835),(112,908),(97,870)]),n,q).tolist()); print('h3',plane('r',disp('r',[(1068,720),(1140,710),(1110,680),(1100,765),(1050,720),(1175,700)]),n,q).tolist())
print('row foot',plane('l',disp('l',[(1300,930),(1300,700)]),n,q).tolist())
