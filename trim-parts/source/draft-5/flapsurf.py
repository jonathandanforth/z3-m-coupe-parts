"""Shape of the side flap as one exact surface: flat back, crease, slanted top lip, second fold, and the rear end rolled in.
All curves were read in three photos of the back (0955, 0956, 0957), solved together (ff6.py, refine.py). Frame: x out of the carpet
face (toward the middle of the car), u rearward from the front edge of the molded back, w up from its cut bottom edge; carpet face x = 0."""
import numpy as np
from scipy.interpolate import make_interp_spline as MI, PchipInterpolator as PC, UnivariateSpline as US, BSpline
SC=148.84/152.1; W0=36.7; TP=2.3; TC=4.; TB=TP+TC
def smin(a,b,k): h=np.maximum(k-abs(a-b),0)/k; return np.minimum(a,b)-h**3*k/6
smax=lambda a,b,k:-smin(-a,-b,k)
lip=lambda u,w:-6.3-1.54*(w-309.)
B_=lambda u,w:.1917*u+.3451*w-183.07
A_=lambda u,w:.4293*u+.1624*w-156.16
S_=lambda u,w:-61+1.5*(u-117.5)+.16*(w-344.5)
SO=[0.] # 1 = the carpet's face: it bridges the tight inner corners that the molded back has
def base(u,w): # depth of the back before the rear roll
    s=SO[0]; S=-61+(1.5-.7*s)*(u-117.5+7*s)+.16*(w-344.5); fl=smin(smin(A_(u,w),B_(u,w),9.+9*s),S,8.+14*s); return smin(-6.3+0*u,smax(lip(u,w),fl,15.+15*s),13.)
_u=np.array([(36.7,227),(54,231),(79,235.5),(104,239.5),(129,243.2),(162,247.3),(195,250.3),(225,251.6),(251,250.6),(271,247.6),(292,242.4),(308,237.),(323,231.6),(333,228.5),(343,226.5),(354,221.8),(363,217),(371,212.5)])
us=US(_u[:,0],_u[:,1]-4.,k=4,s=12.)
_e=np.array([(219.3,-11.7,370.6),(223.7,-13.7,367.8),(229.2,-12.9,361.4),(235.3,-9.9,352.4),(241.8,-5.4,341.9),(249.5,1.2,328.7),(259.8,11.7,309.9),(268.5,23.4,290.9),(275.1,36.3,271.6),(279.7,48.9,252.3),(282.7,60.0,233.5),(284.3,68.3,215.7),(284.8,73.8,198.8),(284.7,76.3,183.1),(284.2,76.5,168.5),(283.4,75.8,154.8),(282.6,75.1,142.),(281.8,74.5,130.1),(281.1,74.3,118.9),(280.6,74.3,108.4),(280.,74.4,98.5),(279.4,74.4,89.3),(278.8,74.4,80.1),(278.4,74.3,70.4),(277.8,73.9,59.4),(276.8,73.,45.8),(276.2,72.6,36.7)])[::-1]
ue=US(_e[:-3,2],_e[:-3,0],k=5,s=3.); xe=US(_e[:-3,2],_e[:-3,1],k=5,s=14.)
wt=US(*np.array([(-6,351.7),(30,352.),(60,352.5),(90,353.2),(117,354.2),(135,356.8),(155,362.),(170,366.8),(185,370.3),(200,372.),(212,371.3)]).T,k=4,s=1.5)
wi=PC([-6,60,100,117,122,126.5,140,160,171,182,186],[344.2,344.3,344.4,344.6,346.,349.,353.2,359.6,364.6,368.6,369.6])
u1=PC([30,37.5,80,121,165,200,238,265,285,300,308,316.5,322,328,345,360],[27.2,27,25.5,25.,22.6,21.6,24.8,26,27.6,31,32.5,19.,21.,27.4,25.3,25])
U2=181.; WE=357.
def w1_(): # top of the line where the roll starts
    w=371.
    for _ in range(60): w=.5*w+.5*float(wt(us(w)))
    return w
WS=w1_()
def roll(w): # section of the roll at height w: start, tangent, radius, angle, straight end
    a=us(w); h=1e-3; m=(base(a+h,w)-base(a-h,w))/(2*h); x0=base(a,w); du,dx=ue(w)-a,xe(w)-x0; n=np.sqrt(1+m*m); t=(du+m*dx)/n; y=(dx-m*du)/n; y=np.maximum(y,1.5)
    c=(t*t+y*y)/(2*y); r=.86*t; r=(r**-6.+(.86*c)**-6.)**(-1/6); L=np.sqrt(np.maximum(t*t+(y-r)**2-r*r,1e-9)); th=np.arctan2(t,r-y)-np.arctan2(L,r); th=np.where(th<0,th+2*np.pi,th); return a,x0,m/n,1/n,r,th,L
def S0(v,w): # back surface in the units of the photo solve
    v=np.asarray(v,float); w=np.asarray(w,float); a,x0,sn,cs,r,th,L=roll(w)
    u=np.select([v<=0,v<=1,v<=2],[4*v,u1(w)*v,u1(w)+(U2-u1(w))*(v-1)],U2+(a-U2)*np.clip(v-2,0,1)); x=base(u,w)
    k=np.clip(v-3,0,1)*th; l=np.clip(v-4,0,1)*L; t=r*np.sin(k)+l*np.cos(k); y=r*(1-np.cos(k))+l*np.sin(k)
    tu=np.minimum(1.15,.75*th); q=np.clip(v-5,0,1)*tu; rr=(12.-3.6*np.exp(-((w-178.)/48.)**2))/tu; t=t+rr*(np.sin(k)-np.sin(k-q)); y=y+rr*(np.cos(k-q)-np.cos(k)) # the carpet runs 8 to 12 mm past the molded edge and springs outward
    return np.stack([np.where(v>3,x0+t*sn+y*cs,x),np.where(v>3,a+t*cs-y*sn,u),w],-1)
def top(v,k): # height of the lines t = 2 (inner edge of the wrapped carpet), 3 (edge of the molded back), 4 (edge of the carpet)
    v=np.asarray(v,float); uu=np.select([v<=0,v<=1,v<=2],[4*v,25.3*v,25.3+(U2-25.3)*(v-1)],U2+(us(WS)-U2)*np.clip(v-2,0,1)); g=np.clip((v-3)/2,0,1); q=WS+(WE-WS)*g**1.8; W=np.where(v>3,q,wt(uu))
    if k==3: return W
    if k==4: return W+np.where(v>3,4-3.*g,4.)
    return np.where(v<=2,np.minimum(wi(uu),W-1.5),W-1.5)
WA=285.
def Wt(v,t): # height for grid line t
    v,t=np.broadcast_arrays(np.asarray(v,float),np.asarray(t,float)); a,b,c=top(v,2),top(v,3),top(v,4)
    lo=W0+11.*np.clip(v-4,0,1)**2.2; return np.select([t<=1,t<=2,t<=3],[lo+(WA-lo)*t,WA+(a-WA)*(t-1),a+(b-a)*(t-2)],b+(c-b)*(t-3))
def pt(v,w): p=S0(v,w); return np.stack([(p[...,0]+6.3)*SC-TB,p[...,1]*SC,(p[...,2]-W0)*SC],-1)
def nrm(v,w):
    v,w=np.broadcast_arrays(np.asarray(v,float),np.asarray(w,float)); k=np.clip(np.floor(v),-1,5); f=v-k; h=1e-4; s=np.where(f<.5,h,-h); a=(pt(v+s,w)-pt(v,w))/s[...,None]; b=(pt(v,w+h)-pt(v,w-h))/(2*h); n=np.cross(a,b); n/=np.linalg.norm(n,axis=-1,keepdims=True); return n
def P(v,t,d):
    w=Wt(v,t); d=np.asarray(d,float); a=pt(v,w)+nrm(v,w)*d[...,None]
    if not (d>TP+.1).any(): return a
    SO[0]=1.; b=pt(v,w)+nrm(v,w)*d[...,None]; SO[0]=0.; return np.where((d>TP+.1)[...,None],b,a)
if __name__=='__main__':
    print('WS',WS); w=np.array([40,80,130,183,230,270,300,320,340,352,360]); 
    for a in zip(w,*[np.round(q,2) for q in roll(w*1.)]): print(a)
    print('normal',nrm(np.array([.5,1.5,3.5,4.5]),np.array([100.,100,100,100])).round(3))
