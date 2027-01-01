import trimesh,numpy as np
from scipy.spatial import ConvexHull
def best(f,lim=248):
    m=trimesh.load(f); N=m.face_normals; A=m.area_faces; hv=m.convex_hull.vertices; hv=hv-hv.mean(0); r=[]
    for th in range(0,181,10):
        for ph in range(0,360,10 if 0<th<180 else 360):
            d=np.array([np.sin(np.radians(th))*np.cos(np.radians(ph)),np.sin(np.radians(th))*np.sin(np.radians(ph)),np.cos(np.radians(th))]); h=hv@d
            if np.ptp(h)>250: continue
            u=np.cross(d,[.3,.5,.81]); u/=np.linalg.norm(u); w=np.cross(d,u); p=np.c_[hv@u,hv@w]; s=min(max(np.ptp(p@np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]),axis=0)) for a in np.radians(range(0,90,3)))
            if s>lim: continue
            c=N@d; r.append((A[c>.76].sum(),d.round(3).tolist(),round(np.ptp(h)),round(s)))
    r.sort(key=lambda t:t[0]); print(f); [print(round(a),d,h,s) for a,d,h,s in r[:6]]; return r[0]
if __name__=='__main__':
    for f in('front_whole.stl','../r3/lower.stl','../r3/arm.stl'): best(f)
