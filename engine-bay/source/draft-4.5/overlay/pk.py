from lin import *
import trimesh
z=np.load('project/w/s2/car3e.npz');S=trimesh.Trimesh(z['v'],z['f'],process=False)
D=(F+UE)/2**.5;SV=(UE-F)/2**.5
def pick(ls,dmax=200):
    """(l,s) -> (t,l,u) on the scan"""
    ls=np.atleast_2d(ls).astype(float);o=O+ls[:,:1]*LE+ls[:,1:]*SV+D*400
    T=S.triangles[S.triangles_center@D<0] if 0 else S.triangles
    # prefilter
    c=S.triangles_center-O;k=(abs(c@LE)<160)&(abs(c@SV)<160);T=S.triangles[k];out=[]
    for p in o:
        e1=T[:,1]-T[:,0];e2=T[:,2]-T[:,0];d=-D;h=np.cross(d,e2);a=(e1*h).sum(1);f=1/np.where(abs(a)<1e-12,np.nan,a);s=p-T[:,0];u=f*(s*h).sum(1);q=np.cross(s,e1);v=f*(q@d);t=f*(e2*q).sum(1)
        g=(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)&(t>0);x=p+d*np.nanmin(t[g]) if g.any() else np.full(3,np.nan);out.append(x-O)
    out=np.array(out);return np.c_[out@F,out@LE,out@UE]
if __name__=='__main__':
    G=dict(shelf_edge=[(-75,46),(-60,46),(-40,46),(-20,46),(-13,45)],corner=[(-10,41),(0,38),(9,36)],bend=[(10,38),(25,35),(40,31),(55,27),(64,22)],join=[(9,36),(-10,31),(-22,25),(-30,15),(-33,5),(-35,-2)],
      ledge=[(-35,-2),(-25,3),(-10,7),(10,8),(20,5.5),(30,3),(42,-1),(52,-8),(62,-18)],mouth=[(-24,-30),(-8,-21),(6,-17),(20,-16),(32,-19),(42,-28)],
      rimtop=[(-50,-30),(-25,-33),(7,-37),(30,-33),(48,-32),(65,-22),(80,-5),(88,8)],rimbot=[(-52,-36),(-20,-50),(0,-51),(40,-49),(55,-42),(80,-20),(90,15)],fins=[(-13,-30),(6.5,-27),(28,-23)],bolts=[(-57,12),(80,16),(64,92)],
      pocket=[(66,32),(72,38),(80,35),(88,30)],wall=[(-60,35),(-40,35),(-40,20),(-30,30),(-45,0)],window=[(12,30),(45,24),(12,10),(40,2)])
    for k,q in G.items():print(k,pick(q).round(1).tolist())
