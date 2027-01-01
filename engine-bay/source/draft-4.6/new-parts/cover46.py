"""4.6: cover of the hood's safety catch, redrawn from corners measured in three open-hood photos (master heights, +10 at the end)"""
import sys;sys.path[:0]=['project/w/cad3/sheets','work/sfm']
from sdfkit import *
S=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1));L=lambda y,ys,vs:np.interp(-y,[-q for q in ys],vs)
O=[(136.2,-560),(136,-540),(137.5,-530),(143,-525.5),(173,-504.3),(193,-492.2),(209,-486),(217.5,-485),(220.6,-491),(222.6,-501),(227.2,-519),(232,-528),(238.4,-535.2),(243.4,-541.6),(251,-545.4),(253,-548),(253.2,-563.5),(249.8,-567.5),(247.6,-571.5),(233.4,-588.2),(212,-594.2),(167,-594.4),(152,-589.5),(141,-577.5)]
def rmax(a,b,r):return np.minimum(np.maximum(a+r,b+r),0)+np.hypot(np.maximum(a+r,0),np.maximum(b+r,0))-r
def sharpstep(d,w):return S(d/w+.5)
def top(x,y):
    s=lambda d,r:.5*(d+np.sqrt(d*d+r*r))
    a=651.3-.075*s(-508-y,3)-.44*s(-546-y,6)+.50*s(-575.5-y,5)              # flange, fold, slope to the lower deck
    # right part: bay round the screw, front rim, lower deck
    fl=642.4;t=S((-511-y)/17);b=651.3-.075*s(-508-y,3);bay=b*(1-t)+fl*t;low=633.9;k=sharpstep(y+566.2,3.4);r=bay*k+low*(1-k)
    wt=(649.6-.03*(-517-y))*k+low*(1-k);w=sharpstep(224.4-x,4.2);r=r*(1-w)+np.maximum(wt,r)*w
    # ramp down to the opening, left face of the wall leaning
    ramp=651.3-.075*s(-508-y,3)-.27*s(-511-y,4);xt=L(y,[-512,-566],[220.2,217.]);xb=L(y,[-512,-575],[218.6,208.8]);g=S((x-xb)/np.maximum(xt-xb,.8));mid=ramp*(1-g)+r*g
    front=S((-575.4-y)/2.2+.5);mid=mid*(1-front)+np.where(x>205,r,a)*front
    xr=L(y,[-515,-575.5,-590],[185.6,191.4,192]);xl=L(y,[-515,-527,-585],[162.5,164.6,181.4]);xf=L(y,[-515,-546,-586],[176.5,180.6,183.]);zf=L(y,[-515,-546,-570,-586],[641.2,636.2,632.6,633.6]);zr=L(y,[-515,-576],[650.4,633.9])
    q=np.minimum(a,a);u=(x-xl)/(xf-xl);v=(x-xf)/(xr-xf);gro=np.where(x<xf,a+(zf-a)*np.clip(u,0,1),zf+(np.minimum(zr,a)-zf)*np.clip(v,0,1))
    yr=L(-x,[-162,-168,-177,-186],[-529.5,-523.2,-517.6,-515.2]);inn=S((yr-y)/3.4)*S((y+586)/6);gro=a+(np.minimum(gro,a)-a)*inn
    h=sharpstep(x-xr,1.6);out=gro*(1-h)+mid*h;return out
def build(h=.45):
    P,lo,n=grid((132,-599,617),(257,-481,659),h);x,y,z=P[...,0],P[...,1],P[...,2];X,Y=x[...,0],y[...,0]
    from scipy.ndimage import gaussian_filter as GF
    T=GF(top(X,Y).astype(float),.75/h);gx,gy=np.gradient(T,h);sl=np.sqrt(1+gx*gx+gy*gy);d=inpoly(X,Y,O);r=2.+5.*S((-505-Y)/25)*S((X-0)/1)*(1-S((X-200)/20))+2.*S((X-200)/20)*S((-566-Y)/3)
    from ortho import hmap,fillz
    xs=lo[0]+h*np.arange(n[0]);ys=lo[1]+h*np.arange(n[1]);_x,_y,H=hmap(['front-panel'],lo[0],lo[0]+h*n[0],lo[1],lo[1]+h*n[1],h)
    H=H.T;H=H[:n[0],:n[1]];H=np.pad(H,((0,n[0]-H.shape[0]),(0,n[1]-H.shape[1])),mode='edge');bad=~np.isfinite(H);H=np.where(bad,600,H)
    from scipy.ndimage import maximum_filter as MF
    H=MF(H,size=int(2.4/h));bot=np.where(H<560,624.6,H+.5)
    gr=(X>161)&(X<194)&(Y>-588)&(Y<-512);T=np.where(gr,np.maximum(T,GF(np.where(H<560,560,H),.8/h)+3.1),T)      # the groove keeps its wall over the sheet
    # field in vertical distance corrected by the slope, eroded maximum for a true wall thickness
    ft=(z-T[...,None])/sl[...,None];fo=rmax(d[...,None]+0*z,ft,r[...,None]);inn=fo+2.3
    f=np.maximum(fo,-inn)
    B=np.maximum(np.maximum(624.6-z,np.where(bad,-9,H+.5)[...,None]-z),-99);f=np.maximum(f,B)
    # opening for the hook, its guide wall
    xb=L(Y,[-512,-575],[218.6,208.8]);op=np.maximum.reduce([191.9-X,X-xb-.2,Y+543.5,-575.2-Y]);op=np.maximum(op,-99)
    gw=np.maximum.reduce([X-xb-2.2,xb-.2-X,Y+541.,-577.-Y])[...,None]+0*z;gw=np.maximum(gw,np.maximum(z-T[...,None]+.6,626-z));f=np.minimum(f,gw)
    f=smax(f,-op[...,None],.8)
    # rivet hole and its seat, screw hole, seam of the small front tab
    f=smax(f,3.3-np.hypot(x-200.7,y+502.7),.5);f=smax(f,3.1-np.hypot(x-232.1,y+550.6),.4)
    e=np.minimum.reduce([np.maximum(abs(X-193.6),np.maximum(-595-Y,Y+583.2)),np.maximum(abs(X-210.),np.maximum(-595-Y,Y+583.2)),np.maximum(abs(Y+583.2),np.maximum(193.6-X,X-210.))])-.35;f=np.maximum(f,-np.maximum(e[...,None],-.9-fo))
    t=mesh(f,lo,h,n);t=polish(t,f,lo,h,n);t.vertices[:,2]+=10;return t
if __name__=='__main__':
    t=build();t=remesh(t,.05,.75,.75,it=4,feat=30);save(t,'hood-latch-cover',cap=17000,fine=36000,out='work/n46');print(t.bounds.round(1).tolist())
