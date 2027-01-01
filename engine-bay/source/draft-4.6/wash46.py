"""4.6: windshield washer tank. Outline, top and taper solved from its edge in five photos of a like car (cameras overlay-check/cameras), groove, lug and cap read by hand.
Local heights = master + 10."""
import sys;sys.path[:0]=['project/w/cad3/sheets','project/w/s2/t46']
from sdfkit import *
PC=np.array([(-353.5,-220),(-377,-329),(-414,-335),(-439,-293),(-555,-290.5),(-580,-245),(-559,-121),(-516,-88.5),(-442,-75),(-350,-69)],float);RC=[51,24,20,20,39,46,44,40,32,30]
Z0=726.2;AX,BY=-.007,.266;Q=(2.35*3,-1.8*3,-4.6*3);TAP=.173
CAPC=np.array((-470.4,-152.1,752.5));GR=(-436.,-302.,18.);PUMP=(-350.5,-223.)
FLP=np.array((-630.,-207.,682.))                                  # button at the end of the lug, on the fender ledge
SP=np.array((-370.6,-199.,570.));SN=np.array((.83,.23,-.5));SN=SN/np.linalg.norm(SN)
def rounded(P,R,m=9):
    o=[];n=len(P)
    for i in range(n):
        a,b,c=P[i-1],P[i],P[(i+1)%n];u=(a-b)/np.hypot(*(a-b));v=(c-b)/np.hypot(*(c-b));h=np.arccos(np.clip(u@v,-1,1))/2;L=min(np.hypot(*(a-b)),np.hypot(*(c-b)))*.49;r=min(R[i],L*np.tan(h));d=r/np.tan(h);w=u+v;cen=b+w/np.hypot(*w)*r/np.sin(h);p1=b+u*d-cen;p2=b+v*d-cen
        for t in np.linspace(0,1,m):q=p1*(1-t)+p2*t;o.append(cen+q/np.hypot(*q)*r)
    return np.array(o)
CT=rounded(PC,RC)
def topz(x,y):
    u=(np.asarray(x)+470)/100;v=(np.asarray(y)+200)/100
    z=Z0+100*AX*u+100*BY*v+Q[0]*u*u+Q[1]*v*v+Q[2]*u*v;return .5*(z+752.-np.sqrt((z-752.)**2+16))        # flat round the filler neck, falling to the front
def rmax(a,b,r):return np.minimum(np.maximum(a+r,b+r),0)+np.hypot(np.maximum(a+r,0),np.maximum(b+r,0))-r
def field(P,neck=True,off=0.):
    x,y,z=P[...,0],P[...,1],P[...,2];s=S2(x,y)
    e=.5;gx=topz(x+e,y)-topz(x-e,y);gy=topz(x,y+e)-topz(x,y-e);t=topz(x,y);top=(z-t)/np.sqrt(1+gx*gx+gy*gy)
    wall=(s+TAP*np.maximum(t-26-z,0))/np.sqrt(1+TAP*TAP);b=rmax(wall,top,24.)
    X,Y,Zz=x,y-4.,z-14.
    f1=plane(np.stack([X,Y,Zz],-1),(-.70,.88,-1),(-470,-240,572));f2=plane(np.stack([X,Y,Zz],-1),(-.72,.42,-1),(-470,-240,569));f3=518.5-z;f4=(694+2.5*(Y+101)+1.15*np.clip(-510-X,-200,0)-Zz)/2.95
    b=smax(b,smax(smax(smax(f1,f2,14),f3,8),f4,14),16)
    g=np.hypot(x-GR[0],y-GR[1])-GR[2]-.05*np.maximum(680-z,0);g=np.maximum(g,(x-GR[0])*0-1e3);b=smax(b,-g,9)                   # upright groove in the front
    px,py=PUMP;h=np.clip((z-646)/40,0,1);r=20.5*np.sqrt(np.clip(1-h**2.,0,1));u=np.maximum(px-x,0);k=np.hypot(u,y-py)-r;k=np.maximum(k,z-686.5);k=np.where(z>646,k*.8,k);b=smax(b,-np.maximum(k,549-z),4)      # pocket for the pump, hidden
    b=smax(b,12.-np.hypot(np.hypot(x+330,y+223),np.maximum(abs(z-616)-14,0)),5)
    if neck:
        rr=np.hypot(x-CAPC[0],y-CAPC[1]);b=smin(b,np.maximum(rr-26.6,np.maximum(z-CAPC[2]+.2,716-z)),2.5)
        # flat lug from the outer side to the fender ledge
        a=np.array((-566.,-209.,675.));q=P-a;d=np.array((FLP-a));L=np.linalg.norm(d);d/=L;w=np.cross((0,0,1.),d);w/=np.linalg.norm(w);n=np.cross(d,w);al=q@d;ww=q@w;nn=q@n
        lug=np.maximum(np.maximum(abs(ww)-15,abs(nn)-2.),np.maximum(-al-8,0*al-1e3));end=np.hypot(np.maximum(al-(L-3),0),ww)-15;lug=np.maximum(np.maximum(lug,end),al-L-12);b=smin(b,lug,5)
    return b
def build(h=1.3,wall=3.):
    global S2
    from scipy.interpolate import RegularGridInterpolator as RI
    lo=np.array((-652.,-346,511));hi=np.array((-322.,-56,760));G,lo,n=grid(lo,hi,h);gx,gy=lo[0]+h*np.arange(n[0]),lo[1]+h*np.arange(n[1]);A,B=np.meshgrid(gx,gy,indexing='ij');s=inpoly(A.astype('f4'),B.astype('f4'),CT)[...,None];S2=lambda x,y:s
    F=field(G);I=field(G,False)+wall;x,y,z=G[...,0],G[...,1],G[...,2];rr=np.hypot(x-CAPC[0],y-CAPC[1])
    I=np.minimum(I,np.maximum(rr-22.7,704-z));I=np.minimum(I,np.maximum(np.hypot(x-PUMP[0],y-PUMP[1])-8.4,np.maximum(z-554,535-z)))
    q=G-SP;a=q@SN;I=np.minimum(I,np.maximum(np.sqrt(np.maximum((q*q).sum(-1)-a*a,0))-10.8,abs(a)-9))
    hole=np.maximum(np.hypot(x-FLP[0],y-FLP[1])-3.6,abs(z-FLP[2])-8)
    F=np.maximum(F,-hole);R=np.maximum(F,-I);inner=mesh(np.maximum(I,-(0*I+1e3)),lo,h,n);out=mesh(F,lo,h,n)
    print('outside',out.volume/1e6,'l, room inside',inner.volume/1e6,'l');t=mesh(R,lo,h,n);t=polish(t,R,lo,h,n);print('raw',len(t.faces),t.bounds.round(1).tolist());return t
if __name__=='__main__':
    t=build(1.6 if 'draft' in sys.argv else 1.2);save(t,'washer-tank',17500,60000,out='work/n46')
