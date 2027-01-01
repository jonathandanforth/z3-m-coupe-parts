"""Heights of the finished front faces against the owner's scan (both from the card's flat face, mm). Writes compare.csv"""
import sys; sys.path[1:1]=['work/w/build']
import numpy as np, trimesh, csv, doorfield as F
a=np.load('work/w/nt/hs.npz'); H=a['H']; ys,zs=a['ys'],a['zs']
N=sys.argv[1].split(','); D=sys.argv[2]; G=np.array([(560.,y,z) for z in zs for y in ys])
def car(Q): P=F.tocar(Q); P[:,1]=1820+1.0147*(P[:,1]-1820); return P
o=car(G); e=car(G+[1,0,0])-o; b=np.full(len(G),np.inf)
for n in N:
    import os; f=f'{D}/{n}.stl'; f=f if os.path.exists(f) else f'work/w/c13/all/{n}.stl'
    t=trimesh.load(f); l,i,_=t.ray.intersects_location(o,e,multiple_hits=True)
    for p,k in zip(l,i): b[k]=min(b[k],(p-o[k])@e[k])
h=(108-b).reshape(H.shape); ok=np.isfinite(h)&np.isfinite(H)&(np.meshgrid(ys,zs)[0]>=926)&(H>-40)&(H<60); d=(h-H)[ok]
print(len(d),'places; mean',d.mean().round(1),'rms',np.sqrt((d**2).mean()).round(1),'within 3 mm',(abs(d)<=3).mean().round(2),'within 5',(abs(d)<=5).mean().round(2))
for j,z in enumerate(zs): print(int(z),' '.join('   .' if not ok[j,i] else f'{h[j,i]-H[j,i]:4.0f}' for i in range(len(ys))))
if len(sys.argv)>3:
    w=csv.writer(open(sys.argv[3],'w')); w.writerow(['y_mm','z_mm','scan_height_mm','file_height_mm']); [w.writerow([int(ys[i]),int(zs[j]),round(float(H[j,i]),1),round(float(h[j,i]),1)]) for j in range(len(zs)) for i in range(len(ys)) if ok[j,i]]
