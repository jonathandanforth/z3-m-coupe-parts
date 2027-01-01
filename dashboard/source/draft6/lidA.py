import time; t0=time.time()
exec(open('pad61.py').read()); print('t',time.time()-t0,flush=True)
from shapely.geometry import LineString
import shapely
# outline
from scipy.interpolate import splprep,splev
ED=np.array([LineString(E0).interpolate(t,normalized=True).coords[0] for t in np.linspace(0,1,900)]); E0_=E0; E0=ED; lo=E0[(E0[:,1]>1000)|((E0[:,0]<-485)&(E0[:,1]>965))]; bot=np.array([lo[abs(lo[:,0]-x)<4][:,1].max() for x in np.arange(-180,-480,-20.)]); low_=np.c_[np.arange(-180,-480,-20.),bot]
up_=np.array([(-478,1006),(-489,1000),(-494,985),(-496,955),(-494,930),(-486,917),(-470,913),(-430,921),(-390,930),(-350,937.5),(-310,942.5),(-275,946.5),(-245,953),(-218,966),(-196,986),(-181,1012),(-172,1042),(-170,1062)],float)
ctl=np.vstack([low_,up_]); print('low',low_.round().tolist()); tk,_=splprep(np.vstack([ctl,ctl[:1]]).T,s=12,per=1); e=np.array(splev(np.linspace(0,1,400,endpoint=False),tk)).T; L_=LineString(np.vstack([e,e[:1]])); n=140; p=np.array([L_.interpolate(t,normalized=True).coords[0] for t in np.linspace(0,1,n,endpoint=False)])
from scipy.ndimage import gaussian_filter1d
p=gaussian_filter1d(p,1.2,axis=0,mode='wrap'); print('outline',p.min(0).round(0),p.max(0).round(0),'area cm2',round(shapely.Polygon(p).area/100,1),'was',round(shapely.Polygon(E0).area/100,1))

xs=np.arange(-520,-149,10.); ys=np.arange(900,1100,8.)
xs=np.arange(-516,-155,9.); ys=np.arange(905,1092,8.5)
bz=shapely.Polygon(p).buffer(4); g=np.array([(x,y) for x in np.arange(-510,-160,6.) for y in np.arange(908,1088,6.) if bz.contains(shapely.Point(x,y))]); 0
XY=np.array([(x,y) for x in xs for y in ys]); ZZ=RBFInterpolator(g[::3],S1(g[::3]),kernel='thin_plate_spline',smoothing=8.)(XY).reshape(len(xs),len(ys)); print('z',ZZ.min().round(),ZZ.max().round())

def frame(u,v):
    cp=np.array([-457.5,988.5]); c=cp+np.array([-u,0.])
    for _ in range(6):
        h=2.; ny=float((S1(c[None]+[0,h])-S1(c[None]-[0,h]))[0]/2/h); c=np.array([cp[0]-u,cp[1]-v/np.sqrt(1+ny*ny)])
    nx=float((S1(c[None]+[h,0])-S1(c[None]-[h,0]))[0]/2/h); return [c[0],c[1],float(S1(c[None])[0]),-nx,-ny,1.]
FR=[]
for t,wt,h_,v in(('AIRBAG',44.,6.,-3.),('SRS',41.,4.4,4.2)):
    wd=[{'I':.4}.get(c,1.) for c in t]; tot=sum(wd)+.22*(len(t)-1); k=wt/tot; x=-wt/2
    for c,w in zip(t,wd): w*=k; FR.append(frame(x+w/2,v)); x+=w+.22*k
np.savez('work/lid_in.npz',p=p,xs=xs,ys=ys,ZZ=ZZ,FR=np.array(FR))
