import trimesh,glob,os,sys,numpy as np
# innermost |X| of every part near the dash end: Y 880..1040, Z 700..800
B=('m-coupe-master','interior','door-inside')
for b in B:
  for f in sorted(glob.glob(b+'/stl/*.stl')+glob.glob(b+'/stl/*/*.stl')):
    if os.path.getsize(f)>60e6: continue
    try: m=trimesh.load(f)
    except Exception as e: continue
    if not hasattr(m,'triangles_center'): continue
    lo,hi=m.bounds
    if hi[1]<930 or lo[1]>1040 or hi[2]<700 or lo[2]>800 or max(abs(lo[0]),abs(hi[0]))<560: continue
    P=m.sample(60000) if len(m.faces) else m.vertices
    P=P[(P[:,1]>900)&(P[:,1]<1030)&(P[:,2]>690)&(P[:,2]<800)&(abs(P[:,0])>500)]
    if len(P)>3:
        a=[ (round(P[(P[:,1]>y)&(P[:,1]<=y+32)][:,0].__abs__().min()) if ((P[:,1]>y)&(P[:,1]<=y+32)).any() else None) for y in(900,932,964,996)]
        print(b.split('/')[-1],os.path.basename(f),a)
