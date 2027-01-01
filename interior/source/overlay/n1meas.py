from ov3 import *
z=np.load('o/n1.npz'); c=camload('o/n1_fit.npz'); dp=z['dp'].astype(float); sc=float(z['sc'])
import scipy.ndimage as nd
def P(u,v,near=14):   # panel point under a photo pixel: depth from the median of the panel around it (openings read through)
    ys,xs=np.mgrid[int(v*sc)-near:int(v*sc)+near+1,int(u*sc)-near:int(u*sc)+near+1]; return pick(c,dp,(u,v),sc)
# plane of the switch strip and of the shifter surround, from model points on their faces
import pickle
B={n:m for n,m,_ in pickle.load(open('work/w/d11/B.pkl','rb'))}
S=B['shifter_surround'].copy(); S.apply_transform(np.diag([-1.,1,1,1])); S.invert()
import trimesh
def hit(uv,pl): o,n=pl; d=np.asarray(c.ray(np.array(uv,float))).ravel()[:3]; return c.C+d*((o-c.C)@n)/(d@n)
def plane(pts): pts=np.array(pts); o=pts.mean(0); n=np.linalg.svd(pts-o)[2][2]; return o,n*np.sign(n[2])
def down(x,y): l,_,_=S.ray.intersects_location([[x,y,600]],[[0,0,-1]]); return l[l[:,2].argmax()] if len(l) else None
strip=[p for x in(-90,-60,-20,20,60,94) for y in(1163,1206,1209) if (p:=down(x,y)) is not None]
PS=plane(strip); print('strip',PS[0].round(1),PS[1].round(3),'dev',np.abs((np.array(strip)-PS[0])@PS[1]).max().round(2))
sur=[p for x in(-88,88) for y in(1240,1280,1320,1360,1395) if (p:=down(x,y)) is not None]; PT_=plane(sur); print('surround',PT_[0].round(1),PT_[1].round(3),'dev',np.abs((np.array(sur)-PT_[0])@PT_[1]).max().round(2))
A=lambda x,y:np.array([x/1.4,y/1.4]); Bq=lambda x,y:np.array([x/1.5+200,y/1.5+850])
def F(uv): q=hit(uv,PS); return q
SLOT={'heater frame':dict(t=A(1125,1118),l=A(1013,1250),r=A(1366,1385)),
'2':dict(t=A(985,1283),l=A(865,1402),b=A(1125,1682)),
'3':dict(t=A(840,1443),l=A(700,1587),r=A(1097,1700),b=A(990,1822)),
'4':dict(t=Bq(420,477),l=Bq(262,632)),
'5':dict(t=Bq(222,672),l=Bq(32,880))}
if __name__=='__main__':
    u=np.cross(PS[1],[1,0,0]); u/=np.linalg.norm(u)      # up the strip
    R={}
    for k,d in SLOT.items():
        o={n:hit(p,PS) for n,p in d.items()}; print(k,{n:(round(q[0],1),round(float((q-PS[0])@u),1)) for n,q in o.items()})
    # same in the model: section of the mirrored surround with the strip plane, 1 mm below the face
    sec=S.section(plane_origin=PS[0]-PS[1]*2,plane_normal=PS[1]); L=[]
    for e in sec.discrete:
        x=e[:,0]; h=(e-PS[0])@u
        if len(e)>4 and abs(h).max()<40 and np.ptp(x)<120: L.append((round(x.min(),1),round(x.max(),1),round(h.min(),1),round(h.max(),1)))
    print('model openings x0 x1 h0 h1',sorted(L))
    print('lighter collar center in photo',hit(A(1335,1105),PS).round(1),'seam on strip', [ (round(hit(np.array(s),PS)[0]),round(float((hit(np.array(s),PS)-PS[0])@u),1)) for s in ((960,579),(236,1329),(600,968))])
    for dep_ in (.6,2,4,8,14):
        sec=S.section(plane_origin=PS[0]-PS[1]*dep_,plane_normal=PS[1]); T=np.eye(4); ex=np.cross(u,PS[1]); M=np.array([ex,u,PS[1]]); T[:3,:3]=M; T[:3,3]=-M@PS[0]
        pl,_=sec.to_2D(to_2D=T); o=[]
        for g in pl.polygons_full:
            for r in g.interiors: b=np.array(r.coords); o.append((round(float(ex[0]*b[:,0].min()+PS[0][0]),1),round(float(ex[0]*b[:,0].max()+PS[0][0]),1),round(b[:,1].min(),1),round(b[:,1].max(),1)))
        print('depth',dep_,sorted([tuple(map(float,t)) for t in o]))
