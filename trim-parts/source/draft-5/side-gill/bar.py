from gs import *
import os
z=np.load('gC.npy'); o,P,S,kn=model(z); V=views(z)
G1U=[(306,583),(313,574),(330,564),(350,560),(380,557),(470,551),(650,557),(832,557),(1050,560),(1189,561),(1400,566),(1545,570),(1750,577),(1880,579.5),(2000,584),(2200,592),(2400,602.5),(2470,607.5)]
G1L=[(306,592),(313,601),(325,607),(350,613),(400,618.5),(510,627),(700,631),(950,633.5),(1200,637.5),(1400,641),(1600,643),(1800,646),(1900,649),(2000,649),(2200,647),(2350,645),(2465,641)]
G2U=[(540,1118),(560,1109),(600,1099),(643,1087),(700,1075),(800,1054),(885,1039),(1000,1020),(1100,1008),(1200,991),(1315,976),(1400,966),(1508,954.5),(1600,942),(1700,931),(1800,921),(1840,917)]
G2L=[(540,1139),(560,1144),(600,1143),(650,1137),(686,1132),(1550,996),(1600,986),(1700,968),(1800,950),(1843,941)]
GRU=[(490,800),(550,788),(650,767),(750,751),(840,737),(900,731),(1000,713),(1080,702),(1150,694),(1250,679),(1350,665),(1400,658),(1500,652),(1550,651),(1596,652)]
GRL=[(497,821),(550,812),(700,790),(830,781),(1524,690),(1574,683),(1610,675)]
OBS=[('1',G1U,'bu'),('1',G1L,'bl'),('2',G2U,'sil'),('2',G2L,'bl'),('r',GRU,'sil'),('r',GRL,'bl')]
Yk=np.array([364.5,372,388,411,446,497,558,618,678,738,783,798,801.]); n=len(Yk)
from scipy.interpolate import PchipInterpolator as PI
z0=np.interp(Yk,[370,803],[659,655]); 
p0=np.r_[z0,[1.,3.5,5,6,6.8,7.2,7.3,7.2,6.5,5.2,4,3.3,1.5],[0.5,4,5,6,7,8,8.5,8,7,5.5,4.5,4,.5],np.zeros(6)]
def prof(p,y): return PI(Yk,p[:n])(y),PI(Yk,np.abs(p[n:2*n]))(y),PI(Yk,p[2*n:3*n])(y)
yy=np.r_[np.linspace(364.5,376,12),np.linspace(380,778,60),np.linspace(782,801.,12)]; th_=np.linspace(0,np.pi,25)
Bk=np.array([364.5,416,497,598,698,801.])
def surf(p):
    base=PI(Bk,p[3*n:3*n+6])(yy)[:,None]
    zc,w,h=prof(p,yy); Zs=zc[:,None]+w[:,None]*np.cos(th_); sk=S(yy,zc); u=S(yy,zc+w); l=S(yy,zc-w)
    X=(u[:,None]*(1+np.cos(th_))/2+l[:,None]*(1-np.cos(th_))/2)+base+h[:,None]*np.sin(th_)**.9; return np.stack([X,np.repeat(yy[:,None],25,1),Zs],-1)
def rs(p,full=0):
    B3=surf(p); r=[]; rep=[]
    for v,ob,k in OBS:
        ob=np.array(ob,float)
        if k=='bu': pl=V[v](B3[:,0])
        elif k=='bl': pl=V[v](B3[:,-1])
        else: q=V[v](B3.reshape(-1,3)).reshape(len(yy),25,2); j=q[:,:,1].argmin(1); pl=q[np.arange(len(yy)),j]
        d=dist(ob,pl); rep.append((v,k,d)); r.append(d/{'1':1.5,'2':2,'r':4}[v])
    for k_,j_ in(('u1i',0),('u2i',0),('u3i',0),('l1i',-1),('l2i',-1),('l3i',-1)): q_=P[PTS.index(k_)]; r.append([(np.interp(q_[1],yy,B3[:,j_,0])-q_[0]-.5)/.7])
    for k_,y_ in(('br',796.),('bf',371.)): q_=P[PTS.index(k_)]; r.append([((np.interp(y_,yy,B3[:,0,0])+np.interp(y_,yy,B3[:,-1,0]))/2-q_[0]+1.)/.6])
    zc,w,h,b=p[:n],p[n:2*n],p[2*n:3*n],p[3*n:]; dd=lambda a:np.diff(np.diff(a)/np.diff(Yk))/np.diff(Yk)[1:]*50
    r+= [dd(zc)/.6,dd(w)[2:-2]/.8,dd(h)[2:-2]/1.5,(h-p0[2*n:3*n])/float(os.environ.get('HP','1.')),(b-np.array([0,2,3,3,3,3.]))/float(os.environ.get('BP','2.')),(w-p0[n:2*n])[-2:]/.5,np.diff(b,2)/1.,np.minimum(0,w-.5)*9]
    return (rep,B3) if full else np.concatenate(r)
if __name__=='__main__':
    s=least_squares(rs,p0,loss='soft_l1',max_nfev=40); np.save('bar.npy',s.x); rep,B3=rs(s.x,1); print(round(s.cost,1))
    for v,k,d in rep: print(v,k,np.sqrt((d**2).mean()).round(2),d.round(1).tolist())
    zc,w,h=s.x[:n],s.x[n:2*n],s.x[2*n:3*n]; print('base',s.x[3*n:].round(1))
    for a in zip(Yk,zc.round(1),w.round(1),h.round(1)): print(*a)
