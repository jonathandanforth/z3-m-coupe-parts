"""Draft 7.2: heater box follows the engine bay 4.6 firewall: whole box (0,-14,+20), pipes at the new holes, joints and cables follow."""
from hb1 import *
sm=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1)); S=np.array([0,-14,20.])
os.makedirs('n9',exist_ok=True); CH=[]
def out(n,t): t.merge_vertices(digits_vertex=4); print(n,t.is_watertight,round(t.volume/1000,2),t.bounds.round().tolist()); t.export(f'n9/{n}.stl'); CH.append(n)
def tr(n): t=trimesh.load(f'n8/{n}.stl'); t.merge_vertices(); return t
def tube(P,r,N=32,R=14.):
    """round pipe with bent corners"""
    P=[np.array(p,float) for p in P]; q=[P[0]]
    for a,b,c in zip(P[:-2],P[1:-1],P[2:]):
        u=(a-b)/np.linalg.norm(a-b); v=(c-b)/np.linalg.norm(c-b); d=min(R,np.linalg.norm(a-b)*.45,np.linalg.norm(c-b)*.45)
        for t in np.linspace(0,1,12): q.append((1-t)**2*(b+u*d)+2*t*(1-t)*b+t*t*(b+v*d))
    q=np.array(q+[P[-1]]); T=np.gradient(q,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); V=[]; n=np.cross(T[0],[0,0,1.]) if abs(T[0][2])<.9 else np.cross(T[0],[1.,0,0])
    for p,t in zip(q,T):
        n=n-t*(n@t); n/=np.linalg.norm(n); b=np.cross(t,n); a=np.linspace(0,2*np.pi,N,endpoint=False); V.append(p+r*(np.cos(a)[:,None]*n+np.sin(a)[:,None]*b))
    k=len(q); V=np.r_[np.vstack(V),q[:1],q[-1:]]; i=np.arange(k-1)[:,None]*N; j=np.arange(N)[None]; a=(i+j).ravel(); b=(i+(j+1)%N).ravel(); F=np.r_[np.c_[a,b,b+N],np.c_[a,b+N,a+N]]; j=j[0]; F=np.r_[F,np.c_[np.full(N,k*N),(j+1)%N,j],np.c_[np.full(N,k*N+1),(k-1)*N+j,(k-1)*N+(j+1)%N]]
    t=trimesh.Trimesh(V,F); t.invert() if t.volume<0 else 0; return t
def u(*T): return trimesh.util.concatenate(T)
HP=[[(159,692-14,616),(222,692-14,616),(221.5,640,617),(221,575,620),(221,521,620)],[(159,658-14,600),(205,658-14,600),(205,610,601),(205,575,602),(205,521,602)]]
AP=[[(-287,632.5,619),(-287,605,619),(-278,575,624),(-278,554.2,624)],[(-312,632.5,632),(-312,605,632),(-303,575,637),(-303,554.2,637)]]
def tidy(ts): 
    m=M.Manifold()
    for t in ts: m=m+M.Manifold(M.Mesh(np.asarray(t.vertices,np.float32),np.asarray(t.faces,np.uint32)))
    g=m.to_mesh(); return trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts)
if __name__=='__main__':
    hp=tidy([tube(p,8.) for p in HP]); ap=tidy([tube(AP[0],8.),tube(AP[1],5.5)])
    for n in BOX:
        if n in('heater_pipes','evaporator_pipes'): continue
        t=tr(n); t.vertices=t.vertices+S; 
        if n=='heater_housing':
            f=lambda t:M.Manifold(M.Mesh(np.asarray(t.vertices,np.float32),np.asarray(t.faces,np.uint32)))
            g=(f(t)-f(tidy([tube(p,8.6) for p in HP]))-f(tidy([tube(AP[0],8.6),tube(AP[1],6.1)]))); g=max(g.decompose(),key=lambda q:q.volume()).to_mesh(); t=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts)
        out(n,t)
    out('heater_pipes',hp); out('evaporator_pipes',ap)
    t=tr('heater_cable_clamp'); t.vertices=t.vertices+S; out('heater_cable_clamp',t)
    for n in('heater_cable_defroster','heater_cable_footwell','heater_cable_temperature'): t=tr(n); v=t.vertices.copy(); t.vertices=v+S*(1-sm((v[:,1]-890)/160))[:,None]; out(n,t)
    t=tr('center_duct'); v=t.vertices.copy(); w=1-sm((v[:,1]-800)/210); t.vertices=v+S*w[:,None]; out('center_duct',t)
    t=tr('side_duct_left'); v=t.vertices.copy(); t.vertices=v+S*(1-sm((v[:,0]-112)/170))[:,None]; out('side_duct_left',t)
    t=tr('condensation_hoses'); v=t.vertices.copy(); t.vertices=v+S*sm((v[:,2]-442)/28)[:,None]; out('condensation_hoses',t)
    open('work/changed9.txt','w').write(' '.join(CH))
    N={n:L(f'n9/{n}.stl') for n in CH}; O={**D,**N}
    for r,k in(('engine-bay/stl/','eb'),('interior/stl/','int')):
        for f in glob.glob(r+'*.stl'):
            b=trimesh.load(f).bounds
            if k=='eb' and not any(q in f for q in('firewall','blower','seal','heater-hose','ac-')): continue
            if (b[0]<[640,1120,830]).all() and (b[1]>[-340,500,430]).all():
                try: O[k+'/'+os.path.basename(f)[:-4]]=L(f).translate((0,0,-10 if k=='eb' else 0))
                except Exception as e: print(f,e)
    bb=lambda m:np.array(m.bounding_box()); seen=set(); print('overlaps')
    for a in CH:
        for n,m in O.items():
            if n==a or (n,a) in seen: continue
            seen.add((a,n)); p,q=bb(N[a]),bb(m)
            if (p[:3]>q[3:]).any() or (q[:3]>p[3:]).any(): continue
            v=(N[a]^m).volume()/1000; v0=(D[a]^D[n]).volume()/1000 if n in D else -1
            if v>.05: print(' ',a,n,'was',round(v0,2),'now',round(v,2),np.round((N[a]^m).bounding_box()).astype(int).tolist())
    for a,b in(('heater_housing','center_duct'),('heater_housing','side_duct_left'),('heater_housing','condensation_hoses')): print(a,b,'gap',round(N[a].min_gap(N[b],20),2))
    for b in[k for k in O if k[:3]=='eb/']: 
        for a in('heater_housing','heater_pipes','evaporator_pipes'):
            g=N[a].min_gap(O[b],15); 
            if g<15: print('  ',a,b,round(g,1),'was',round(D[a].min_gap(O[b],15),1))
