import sys; n=sys.argv[1]; sys.argv=['x']
exec(open('step7.py').read().split("R=[(os.path")[0].replace("I_,N_=int(sys.argv[1]),int(sys.argv[2]); sys.argv=['x']",''))
import lid9,shutil; o=n+'.step'
if not os.path.exists('st7b/'+o): shutil.copy('st7/'+o,'st7b/'+o)
Q=[warp(x,lid9.L,16.) for x in smap(rd('st7b/'+o),TopAbs_SOLID)]; save(Q,o); print(n,len(Q),'vol',round(sum(vol(x) for x in Q),1),'stl',round(trimesh.load(f'n7/{n}.stl').volume/1e3,1),'valid',all(BRepCheck_Analyzer(x).IsValid() for x in Q))
