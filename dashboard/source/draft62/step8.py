import sys; n=sys.argv[1]; sys.argv=['x']
src=open('step7.py').read().split("R=[(os.path")[0].replace("I_,N_=int(sys.argv[1]),int(sys.argv[2]); sys.argv=['x']",''); exec(src)
import end8,shutil
f=(lambda X:(lambda w:np.where(w[:,:1]>400,end8.V(w),w))(end8.E(np.atleast_2d(X)))) if n in('side_vent_left','vent_tabs','vent_wheels','vent_marks') else (lambda X:end8.E(np.atleast_2d(X)))
o='dash_'+n+'.step'; os.makedirs('st7b',exist_ok=True)
if not os.path.exists('st7b/'+o): shutil.copy('st7/'+o,'st7b/'+o)
s=rd('st7b/'+o); Q=[]
for x in smap(s,TopAbs_SOLID) or [s]:
    Q.append(warp(x,f,16.) if cen(x)[0]>400 else x)
save(Q,o); m=trimesh.load(f'n7/{n}.stl'); print(n,len(Q),'vol',round(sum(vol(x) for x in Q),1),'stl',round(m.volume/1e3,1),'valid',all(BRepCheck_Analyzer(x).IsValid() for x in Q))
