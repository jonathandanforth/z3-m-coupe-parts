"""4.5: bolts of the front cover. The two upper ones are the same bolt with the same 26 mm washer (both photos), standing along the engine's own upright; the third keeps its place"""
from cover45 import *
q=[b for b in trimesh.load('project/w/s2/timing-cover-bolts-44.stl').split()];o=[]
src=min(q,key=lambda b:abs(loc(b.vertices.mean(0))[1]-74.7));from scipy.spatial.transform import Rotation as Ro
v0=src.vertices.copy();c0=v0.mean(0);I=src.moment_inertia;w,V=np.linalg.eigh(I);k=int(np.argmax([abs(w[i]-(w.sum()-w[i])/2) for i in range(3)]));ax=V[:,k];ax=ax*np.sign(ax@(np.array((0,0,1))@R3))
p=v0-c0;a=p@ax;r=np.linalg.norm(p-np.outer(a,ax),axis=1);under=a[r>8].min();ctr=p[r>12].mean(0);ctr-=ax*(ctr@ax);p=p-ctr
for f,wn in((LOW,WN),(UBS,UBA)):
    wn=np.asarray(wn)/np.linalg.norm(wn);n=wn@R3;v=np.cross(ax,n);R=Ro.from_rotvec(v/np.linalg.norm(v)*np.arccos(np.clip(ax@n,-1,1))).as_matrix() if np.linalg.norm(v)>1e-7 else np.eye(3)
    x=p@R.T;h=x@n;rad_=x-np.outer(h,n);b=trimesh.Trimesh(rad_*.875+np.outer(h-under,n)+car(f)+n*.2,src.faces);o.append(b);print(loc(b.vertices.mean(0)).round(1),'washer',round(float(np.linalg.norm(rad_,axis=1).max()*1.75),1),'length',round(float(np.ptp(h)),1))
o+=[b for b in q if abs(loc(b.vertices.mean(0))[1]+213.6)<9]
t=trimesh.util.concatenate(o);t.export('work/n45/timing-cover-bolts.stl');t.export('work/n45/fine/timing-cover-bolts.stl');print(len(o),t.is_watertight)
