"""Draft 7: all parts that follow the redrawn ends. n7 -> n8"""
import numpy as np,trimesh,glob,os,shutil,scipy.sparse as sp
from left18 import M3,T3,sm
A=np.load('work/A18.npy'); TT=np.load('work/TT18.npz'); F=np.diag([-1,1,1,1.])
def comp(m): m=m.copy(); m.merge_vertices(digits_vertex=4); return m.split(only_watertight=False)
def save(n,m,vis=''): m.merge_vertices(digits_vertex=4); m.export(f'n8/{n}.stl'); print(f'{n:22s}',m.is_watertight,round(m.volume/1e3,2),m.bounds.round(1).tolist(),vis)
cat=trimesh.util.concatenate; u=lambda k:trimesh.load(f'work/u_{k}.stl'); r=lambda k:trimesh.load(f'work/r_{k}.stl')
done={'driver_cover','passenger_cover','window_outlet_left','window_outlet_right'}
for s,g in(('left',u),('right',r)): save(f'side_vent_{s}',T3(M3(g('frame'))+M3(g('grille')))); done.add(f'side_vent_{s}')
for n,k in(('vent_tabs',('tab',)),('vent_wheels',('wheel',)),('vent_marks',('m0','m1','m2'))):
    c=[x for x in comp(trimesh.load(f'n7/{n}.stl')) if abs(x.bounds[:,0].mean())<400]; print(n,'center pieces kept',len(c)); save(n,cat(c+[g(q) for g in(u,r) for q in k])); done.add(n)
for n,k in(('switch_panel_left','panel'),('light_switch','knob'),('light_switch_rim','rim')): save(n,u(k)); done.add(n)
save('light_switch_body',T3(M3(u('body'))-M3(u('knob')))); done.add('light_switch_body')
# symbols: old raised signs wrapped onto the new plaque (arc through the vent's axis)
m=trimesh.load('n7/light_switch_symbols.stl'); v=m.vertices; c=(m.bounds[0]+m.bounds[1])/2; print('symbols',m.bounds.round(1).tolist())
old=trimesh.load('n7/switch_panel_left.stl'); U=np.array([1,0,0.]); q=v-c; n0=np.linalg.svd(q-q.mean(0),full_matrices=False)[2][2]; n0*=np.sign(n0[1]); up=np.array([0,0,1.])-n0*n0[2]; up/=np.linalg.norm(up); ri=np.cross(up,n0); x=-(q@ri)*np.sign(ri[0]) ; y=q@up; h=q@n0; h-=h.min(); print('sign size',np.ptp(x).round(1),np.ptp(y).round(1),np.ptp(h).round(2))
R0=45.5; yc=-.5-5.; a=(yc+y)/R0; rr=R0-.95-.3+h*(.55/max(h.max(),1e-6)); lx=35+x; P=np.c_[lx,5+rr*np.sin(a),-23+rr*np.cos(a)]; m.vertices=trimesh.transform_points(P,A); m.invert() if m.volume<0 else 0; save('light_switch_symbols',m); done.add('light_switch_symbols')
# seals and ducts follow the vents and outlets
def vshift(s):
    o=trimesh.load(f'n7/side_vent_{s}.stl'); b=o.bounds; g=trimesh.load(f'n8/side_vent_{s}.stl').bounds; return np.array([g[:,0].mean()-b[:,0].mean(),g[0,1]-b[0,1],g[:,2].mean()-b[:,2].mean()])
D={'left':vshift('left'),'right':vshift('right')}; print('vents moved',{k:v.round(1).tolist() for k,v in D.items()})
def move(n,f):
    m=trimesh.load(f'n7/{n}.stl'); m.merge_vertices(digits_vertex=4); m.vertices=f(m.vertices.copy()); save(n,m); done.add(n)
def seal(v): L=v[:,0]>0; v[L]+=D['left']; v[~L]+=D['right']; a=np.abs(v[:,0]); v[:,0]=np.where(a>590,np.sign(v[:,0])*(590+(a-590)*.66),v[:,0]); return v
move('side_vent_seal',seal)
for s,sg in(('left',1),('right',-1)):
    move(f'side_duct_{s}',lambda v:v+D[s]*(sm((v[:,0]*sg-430)/130)*1.)[:,None])
    T=TT['L' if s=='left' else 'R']; o=trimesh.load(f'n7/window_outlet_{s}.stl').vertices; nw=trimesh.load(f'n8/window_outlet_{s}.stl').vertices; k=lambda q:np.array([(q[:,0].min()+q[:,0].max())/2,q[q[:,2]<q[:,2].min()+6].mean(0)[1],q[:,2].min()]); d=k(nw)-k(o); print('duct end moves',d.round(1)); move(f'window_duct_{s}',lambda v:v+d*sm((v[:,1]-872)/80)[:,None])
for f in glob.glob('n7/*.stl'):
    n=os.path.basename(f)[:-4]
    if n not in done: shutil.copy(f,f'n8/{n}.stl')
print(len(glob.glob('n7/*.stl')),len(glob.glob('n8/*.stl'))); open('work/changed8.txt','w').write('\n'.join(sorted(done)))
