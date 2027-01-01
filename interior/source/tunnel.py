"""Outside of the floor pan's transmission tunnel (underbody model), as sections along the car."""
from base import *
A_=[(0,462),(140,462),(170,459),(190,452),(205,444),(222,430),(240,407),(256,380),(257,202)]
B_=[(0,458),(120,457),(150,452),(170,444),(185,434),(200,420),(222,384),(229,340),(230,202)]
E_=[(0,455),(130,447),(150,437),(165,431),(180,417),(192,400),(200,383),(206,340),(207,202)]
F_=[(0,452),(120,446),(135,436),(150,422),(165,407),(174,393),(180,379),(189,340),(190,202)]
C_=[(0,448),(76,448),(100,441),(120,428),(140,410),(150,396),(162,372),(168,340),(169,202)]
D_=[(0,412),(80,412),(100,412),(120,411),(140,405),(150,395),(162,372),(168,340),(169,202)]
ST=[(560,A_),(1068,A_),(1100,B_),(1130,E_),(1160,F_),(1200,C_),(1300,C_),(1400,D_),(1822,D_)]; TY=(612,1810)
def off(p,g):
    P=np.array(p,float); d=np.diff(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.c_[-d[:,1],d[:,0]]; m=np.r_[[[0,1]],n[1:]+n[:-1],[[1,0]]]
    for k in range(1,len(P)-1): m[k]/=np.dot(m[k],n[k])
    m[:,:]=np.where(m==0,0,m); return P+m*g
def full(p,g,zb=None):
    q=off(p,g); q[-1,1]=zb if zb else 210; q[-1,0]=p[-1][0]+g; r=[(-x,z) for x,z in q[:0:-1]]+[(x,z) for x,z in q]; return r
def secs(g,y0,y1,zb):
    o=[]
    for (ya,a),(yb,b) in zip(ST[:-1],ST[1:]):
        for y in(ya,yb):
            pass
    ys=[y0]+[y for y,_ in ST if y0<y<y1]+[y1]
    for y in ys:
        k=max(i for i,(q,_) in enumerate(ST[:-1]) if q<=y); (ya,a),(yb,b)=ST[k],ST[k+1]; t=(y-ya)/(yb-ya); p=[tuple(np.array(u)*(1-t)+np.array(v)*t) for u,v in zip(a,b)]; o.append((y,full(p,g,zb)))
    return o
def env(g0,g1,yr):
    a=secs(g1,*yr,210); b=secs(g0,*yr,210); return polyloft([[(x,y,z) for x,z in p]+[(x,y,z) for x,z in q[::-1]] for (y,p),(_,q) in zip(a,b)])
def solid_env(g,y0=562,y1=1822): return polyloft([[(x,y,z) for x,z in p] for y,p in secs(g,y0,y1,150)])

HU=[(652,350,257),(1068,350,257),(1100,346,256),(1130,322,254),(1160,306,252),(1200,284,250),(1250,252,247),(1264,240,206)]
def hump(g): # raised place in the pan over the outer front pipe, passenger side only
    return polyloft([[(-x-g,y+(g if y>1260 else 0),190),(-x-g,y+(g if y>1260 else 0),h+g-8),(-x+8-g,y+(g if y>1260 else 0),h+g),(-120,y+(g if y>1260 else 0),h+g),(-120,y+(g if y>1260 else 0),190)] for y,x,h in [(y,x+10,h) for y,x,h in HU]])
