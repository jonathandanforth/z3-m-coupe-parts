"""Clean moulded outlines: straight or gently bowed sides with proper corner radii, in photo pixels."""
import numpy as np
from scipy.interpolate import CubicSpline
def ln(P,n=40):   # straight for two points, one smooth curve for more
    P=np.array(P,float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.linspace(0,s[-1],n); return np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])] if len(P)==2 else CubicSpline(s,P)(t)
def bow(a,b,h,n=40): a,b=np.array(a,float),np.array(b,float); t=np.linspace(0,1,n)[:,None]; d=b-a; return a+d*t+np.array([d[1],-d[0]])/np.hypot(*d)*h*4*t*(1-t)
def loop(sides,cut,step=2.):   # sides head to tail; cut[i] = how far the corner before side i reaches along both sides
    A=lambda P:np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; at=lambda P,s:np.array([np.interp(s,A(P),P[:,k]) for k in(0,1)]); o=[]; n=len(sides)
    for i,P in enumerate(sides):
        L=A(P)[-1]; a,b=cut[i],cut[(i+1)%n]; s=np.linspace(a,L-b,max(2,int((L-a-b)/step))); o.append(np.c_[np.interp(s,A(P),P[:,0]),np.interp(s,A(P),P[:,1])])
        if b>0:
            Q=sides[(i+1)%n]; p0,p3=at(P,L-b),at(Q,b); p1,p2=p0+(at(P,L-.45*b)-p0),p3+(at(Q,.45*b)-p3); t=np.linspace(0,1,14)[1:-1,None]; o.append((1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*p3)
    P=np.vstack(o); return P[np.r_[True,np.hypot(*np.diff(P,axis=0).T)>.3]]
