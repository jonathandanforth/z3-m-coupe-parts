from hf import *
zb=lambda x:np.interp(np.abs(x),[0,150,300,450,560,620,665],[894,892,886,872,852,838,823])
mir=lambda P:np.asarray(P)*[-1,1,1]
# --- main pad, height along Z
pad=HF(0,(-680,680),(-1100,-560),6)
yb0=lambda x:np.interp(np.abs(x),[0,200,320,420,500,560,610,650,670],[676,677,683,700,722,748,778,812,832])
# front edge moved back to the windshield of 28 Dec 10:50 UTC, height kept: shift along y, fading out toward the rear
from scipy.interpolate import PchipInterpolator
_kx=np.array([0,100,200,300,400,480,520,560,600,630,655,700])/1.025; _ky=np.array([16,23,37,53,60,60,55,48,36,14,1,0])/1.0236; _p0=PchipInterpolator(_kx,_ky); _s0=float(_p0(97.)),float(_p0(97.,1)); _sh=lambda x:np.where(x<97,_s0[0]-_s0[1]*97/2+_s0[1]*x*x/194,_p0(x))   # rounded at the centre line
back_=lambda x:_sh(np.clip(np.abs(x),0,680))
def warp(x,y): u=np.clip((np.asarray(y,float)-yb0(x)-12)/165,0,1); return y+back_(x)*(1-u*u*(3-2*u))
yb=lambda x:yb0(x)+back_(x)
xs=np.linspace(-668,668,80); pad.add(np.c_[xs,yb(xs),zb(xs)],1)
ys=np.linspace(-103,103,15); 
for y,z in((1077,814),(1060,819.5),(1040,825)): pad.add(np.c_[ys,0*ys+y,0*ys+z],1.)
pad.add([[s*655,922,785] for s in(1,-1)]+[[s*665,850,819] for s in(1,-1)],3); pad.add([[0,880,866]],4)
pad.solve()
fp=lambda x,y:pad.ev(np.asarray(x,float),-np.asarray(y,float))[...,2]
def seam(n=120):
    a=pad.hit(dens(SEAM_L,60))[0]; b=mir(pad.hit(dens(SEAM_R,90))[0]); return a,b
if __name__=='__main__':
    np.set_printoptions(suppress=True,precision=0,linewidth=150)
    a,b=seam(); print(a[::5]); print(b[::6]); print('proj pad front',proj([[103,1077,814],[-103,1077,814]]))
    print('strip back L',on(np.array([(655,484),(560,498),(470,515),(375,534),(300,556)],float),z=np.array([888,884,878,868,858])).round()); print('strip back R',on(np.array([(985,465),(1150,463),(1300,470),(1400,484),(1480,497)],float),z=np.array([893,892,888,882,874])).round())
