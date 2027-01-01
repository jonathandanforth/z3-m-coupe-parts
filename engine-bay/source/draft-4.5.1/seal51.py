"""rubber seal of the control unit box: round bead on top, ribbed skirt down the outside (photo T and scan). Upright edge of the fender wall under it"""
import sys;sys.argv=['x']
from sdfkit import *
import cowl45 as C
from scipy.interpolate import splprep,splev
D3='project/w/d3/stl/';OUT='work/n51/';os.makedirs(OUT+'fine',exist_ok=True)
SEAL=np.array([(-560,183,771),(-500,187,784),(-470,199,783),(-447,212,782),(-428,226,780),(-411,240,777),(-397,254,776),(-385,269,780),(-378,286,785),(-374,310,799),(-372,335,802),(-370,362,800),(-367,395,780),(-362,430,782),(-354,465,787),(-346,490,793),(-339,517,800),(-339,545,801),(-349,570,794),(-370,590,799),(-410,601,800),(-460,603,794),(-520,603,791),(-580,602,788),(-620,601,776),(-660,599,765),(-684,589,760),(-693,562,760),(-694,500,764),(-695,400,766),(-696,300,758),(-695,215,755),(-688,192,756),(-665,183,759),(-620,181,765),(-560,183,771)],float)
def path(n,s=70.):
    p=SEAL[:-1];p=np.r_[p,p[:1]];t,_=splprep(p.T,s=s,k=3,per=True);c=np.array(splev(np.linspace(0,1,4001),t)).T;i=np.argmin(np.hypot(c[:,0]+560,c[:,1]-183));c=np.r_[c[i:-1],c[:i+1]]
    l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];L=np.linspace(.4,l[-1]-.4,n);return np.stack([np.interp(L,l,c[:,k]) for k in range(3)],1)
def loft(P,prof):
    T=np.gradient(P,axis=0);T[:,2]=0;T/=np.linalg.norm(T,axis=1)[:,None];S=np.c_[-T[:,1],T[:,0],np.zeros(len(T))];p=np.asarray(prof,float)
    V=(P[:,None]+S[:,None]*p[None,:,:1]+np.array([0,0,1.])*p[None,:,1:]).reshape(-1,3);k=len(p);n=len(P);F=[]
    for i in range(n-1):
        for j in range(k):a,b,c,d=i*k+j,i*k+(j+1)%k,(i+1)*k+j,(i+1)*k+(j+1)%k;F+=[(a,b,d),(a,d,c)]
    import mapbox_earcut as E
    q=E.triangulate_float64(p,np.array([k])).reshape(-1,3);F+=[tuple(x[::-1]) for x in q]+[tuple(x+(n-1)*k) for x in q]
    m=trimesh.Trimesh(V,F);m.fix_normals();m.invert() if m.volume<0 else None;return m
def prof(n=22):
    a=np.radians(np.linspace(-48,196,n));b=np.c_[1.2+7.7*np.cos(a),-7.3+7.7*np.sin(a)]
    return np.r_[[(1.7,-9.2),(1.7,-17),(4.6,-17),(5.4,-16.2),(5.2,-13.6)],b,[(-9.2,-10.6),(-9.9,-11.6),(-9.2,-12.8),(-7.4,-13.8),(-9.9,-15.2),(-10.6,-16.3),(-9.8,-17.6),(-7.9,-18.6),(-10.9,-20.8),(-11.5,-22.4),(-10.4,-23.4),(-8.6,-22.6),(-5.,-18),(-1.7,-17),(-1.7,-9.2)]]
def clipm(m):
    p=C.smp(C.SEALP,6);d=np.gradient(p,axis=0);d/=np.hypot(*d.T)[:,None];e=p+np.c_[d[:,1],-d[:,0]]*10.9;e=e[e[:,0]<-250]
    P=[tuple(q) for q in e]+[(-250,700),(-760,700),(-760,e[0][1])];ar=sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P)));P=P if ar>0 else P[::-1]
    return m-M.CrossSection([np.array(P)]).extrude(300).translate((0,0,650))
if __name__=='__main__':
    for nm,n,q in((OUT+'fine/',420,26),(OUT,150,14)):
        k=clipm(man(loft(path(n),prof(q))));L=sorted(k.decompose(),key=lambda a:-a.volume());print([round(a.volume()/1e3,1) for a in L]);t=trimesh.util.concatenate([unman(a) for a in L[:2] if a.volume()>500]);t.export(nm+'control-box-seal.stl');print(t.is_watertight,len(t.faces),t.bounds.round(1).tolist())
    P=path(420);P=P[(P[:,0]<-688)&(P[:,1]>204)&(P[:,1]<566)];
    m=trimesh.load(D3+'fender-side-wall-right.stl');lo=727.6
    T=np.gradient(P,axis=0);T[:,2]=0;T/=np.linalg.norm(T,axis=1)[:,None];S=np.c_[-T[:,1],T[:,0],np.zeros(len(T))];V=np.concatenate([np.stack([P-S*1.1,P+S*1.1],1),np.stack([P+S*1.1,P-S*1.1],1)],1);V[:,:2,2]=lo;V[:,2:,2]=P[:,None,2]-9.8
    R=np.array([trimesh.ray.ray_triangle.RayMeshIntersector(m).intersects_location([[p[0],p[1],900.]],[[0,0,-1.]])[0][:,2].max(initial=np.nan) for p in P]);print('flange under it',np.nanmin(R),np.nanmax(R),np.isnan(R).sum());V[:,:2,2]=np.where(np.isnan(R),lo,R-1.2)[:,None]
    F=[];n=len(P)
    for i in range(n-1):
        for j in range(4):a,b,c,d=i*4+j,i*4+(j+1)%4,(i+1)*4+j,(i+1)*4+(j+1)%4;F+=[(a,b,d),(a,d,c)]
    F+=[(0,2,1),(0,3,2)]+[(4*n-4+a,4*n-4+b,4*n-4+c) for a,b,c in((0,1,2),(0,2,3))];w=trimesh.Trimesh(V.reshape(-1,3),F);w.fix_normals();w.invert() if w.volume<0 else None
    q=man(m)+man(w);L=sorted(q.decompose(),key=lambda a:-a.volume());print('wall',[round(a.volume()/1e3,2) for a in L]);t=unman(L[0])
    for d in('','fine/'):t.export(OUT+d+'fender-side-wall-right.stl')
    print(t.is_watertight,len(t.faces))
