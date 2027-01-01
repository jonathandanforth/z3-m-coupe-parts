"""Panel behind the seats: planes, arcs and round edges fitted to the owner's scan (raw.py). n(x,u) above the flat wings."""
import numpy as np
def smin(a,b,r):      # round convex edge between two slopes, r about the radius for a right angle
    h=np.clip(r-np.abs(a-b),0,None)/r; return np.minimum(a,b)-h*h*r*.25
def smax(a,b,r): return -smin(-a,-b,r)
P0=dict(w=235.,k0=.0029,k1=.0000293,km=.0080,m=.70, f0=60.6,f1=.094, xe0=79.5,xe1=.05, s=1.0, rc=20.,rv=5., B=67.5,ub=154.,RT=46.,us=209.,ms=1.55,RB=15., rt=12., st=5.8,xe2=0.,sk=1.5)
def side(x,u,p):
    k=p['k0']+p['k1']*u; k=smin(k,p['km']+0*k,.002); k=np.maximum(k,.0005); t=np.clip(p['w']-x,0,None); tl=p['m']/np.sqrt(1+p['m']**2)/k
    arc=np.where(t<tl,t,tl); R=1/k; return R-np.sqrt(R*R-arc**2)+p['m']*np.clip(t-tl,0,None)
def ramp(u,p):      # brow, round, straight, round, flat: ramp line n = ms*(ur-u)
    ms=p['ms']; c=np.sqrt(1+ms*ms); a=p['B']; un=p['ub']        # convex arc starts at un
    sn=ms/c; cs=1/c; u1=un+p['RT']*sn; n1=a-p['RT']*(1-cs)
    hb=p['RB']*(1-cs); u2=u1+(n1-hb)/ms; u3=u2+p['RB']*sn
    d=np.clip(u-un,0,p['RT']*sn); e=np.clip(u3-u,0,p['RB']*sn)
    return np.where(u<un,a,np.where(u<u1,a-p['RT']+np.sqrt(p['RT']**2-d*d),np.where(u<u2,n1-ms*(u-u1),p['RB']-np.sqrt(p['RB']**2-e*e))))
def front(u,p):
    return p['f0']+p['f1']*u+p['st']*1.35*foot(u)
def foot(u): st=np.clip((-140-u)/16,0,1); return st*st*(3-2*st)      # collar at the foot, 16 mm long slope
def surf(x,u,p=P0):
    x=np.abs(np.asarray(x,float)); u=np.asarray(u,float); F=front(u,p); xe=p['xe0']-p['xe1']*np.clip(-20-u,0,None)-p['xe2']*np.clip(-70-u,0,None)**2/100
    steep=p['f0']+p['f1']*u-p['s']*(x-xe)+p['sk']*p['st']*1.35*foot(u); sd=side(x,u,p); lo=smax(sd,steep,p['rc'])
    T=np.where(u<82,F,np.maximum(ramp(u,p),0)); r=np.where(u<82,p['rv'],p['rt']); return np.maximum(smin(T,lo,r),0*x) if True else 0
