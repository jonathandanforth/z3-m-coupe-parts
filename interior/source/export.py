import sys,os,json,importlib; from base import *; import trimesh
O='work/w/out'; os.makedirs(O,exist_ok=True); mod=sys.argv[1]
if mod=='place': import console; console.REG0=list(REG); REG.clear()
importlib.import_module(mod); meta=[]
CUTS={'seat_side_cover_outer':['seat_cushion'],'console_body':['storage_box','rear_end_tray','@'],'belt_buckle':['belt_buckle_button','@@'],'rear_speaker_cover':['headliner'],
'armrest_front_base':['lid_hinge_sleeve','lid_hinge_rod','storage_box'],'armrest_cupholder':['console_body']}
import base; ALL={r['name']:r['sol'] for r in (console.REG0 if mod=='place' else [])+REG}
for r in REG:
    for c in CUTS.get(r['name'],[]):
        t=__import__('tunnel3').flanks() if c=='@@' else __import__('tunnel').solid_env(7.5)+bx(-130,130,1815,1990,300,419.5) if c=='@' else bx(-492,-214,1822,2062,430,460) if c=='#' else import_step('trim-parts/car/'+c[1:]+'.step').solids()[0] if c[0]=='!' else mx(ALL[c[1:]]) if c[0]=='~' else ALL[c]
        q=r['sol']-t; k=[x for x in q.solids() if x.volume>200]; r['sol']=k[0] if len(k)==1 else max(k,key=lambda x:x.volume); r['mesh']=None
    if r['name']=='console_body': import consoleside; r['sol']=consoleside.leather(r['sol'])          # flared front end of the sides, last
from surfmesh import fmesh
def tm(s):
    for tol,ang in((.06,.2),(.12,.25),(.2,.35),(.35,.5),(.6,.7)):
        m=fmesh(s,tol,ang)
        if len(m.faces)<19500: return m
    return m
def lighter(m,n=15000):
    import pyvista as pv; from scipy.spatial import cKDTree
    g0=pv.PolyData(np.array(m.vertices),np.c_[np.full(len(m.faces),3),m.faces].ravel()); best=None
    for f in(lambda:g0.decimate(1-n/len(m.faces),volume_preservation=True),lambda:g0.decimate(1-(n-400)/len(m.faces)),lambda:g0.decimate_pro(1-n/len(m.faces),preserve_topology=True)):
        g=f(); k=trimesh.Trimesh(g.points,g.faces.reshape(-1,4)[:,1:]); best=best or k
        if k.is_watertight: return k
    return best
def closed(s):
    for tol,ang,dg in itertools.product((.08,.15,.3),(.2,.35,.5),(3,2)):
        m=fmesh(s,tol,ang,dg); m.update_faces(m.unique_faces())
        if m.is_watertight and len(m.faces)<20000: return m
    return None
# CONSOLE GROUP: everything on the center console is drawn where the phone scan first put it, then moved as one block (four matched photos, 29 December)
GRP=lambda n:mod in('console','shifter','knob') or n.startswith(('console_','armrest_','climate_lever','storage_tray_mat','airbag_control_unit','handbrake_')) or n=='audio_wiring'
DG=(0,26,-4)
if mod in('console','shifter','knob','place','small','hidden'):
    RAW='work/w/raw'; os.makedirs(RAW,exist_ok=True)
    for r in REG:
        if GRP(r['name']):
            export_step(r['sol'],f"{RAW}/{r['name']}.step"); m_=r['mesh'] if r['mesh'] is not None else fmesh(r['sol'],.15,.3); m_.export(f"{RAW}/{r['name']}.stl")
            r['sol']=Pos(*DG)*r['sol']
            if r['mesh'] is not None: r['mesh']=r['mesh'].copy(); r['mesh'].apply_translation(DG)
if mod=='hidden':
    for r in REG:
        if r['name'] in('seat_back_frame','seat_occupancy_mat','seat_back_release_cable','seat_heating_cushion','seat_heating_backrest'):
            r['sol']=Pos(0,-38,0)*r['sol']
            if r['mesh'] is not None: r['mesh']=r['mesh'].copy(); r['mesh'].apply_translation((0,-38,0))
# SEATS: slid 38 mm forward on their rails, clear of the sloped wall behind them (underbody model, 29 December); the rails on the floor stay
if mod in('seats','frames'):
    for r in REG:
        if r['name'] in('seat_floor_rail','seat_rail_bolts'): continue
        d_=(0,-38,6.5 if r['name']=='seat_wiring' else 0); r['sol']=Pos(*d_)*r['sol']
        if r['mesh'] is not None: r['mesh']=r['mesh'].copy(); r['mesh'].apply_translation(d_)
import itertools, doorstretch; os.makedirs('work/w/raw',exist_ok=True)
for r in REG:
    m=r['mesh'] if r['mesh'] is not None else tm(r['sol']); m=m.copy()
    if not m.is_watertight: m=closed(r['sol']) or m
    if not m.is_watertight:
        import collections; ev=all(v%2==0 for v in collections.Counter(map(tuple,m.edges_sorted)).values())
        if ev: print('touching edges only',r['name'])
        import pymeshfix; k=pymeshfix.MeshFix(np.array(m.vertices),np.array(m.faces)); k.repair(joincomp=True); m=m if ev else trimesh.Trimesh(k.points,k.faces); print('repaired',r['name'],round(m.volume/1e3,1),'cc, solid',round(r['sol'].volume/1e3,1))
    if not m.is_watertight:
        from unpinch import unpinch; m=unpinch(m)
    if len(m.faces)>=19500:
        k_=lighter(m,19000)
        m=k_ if k_.is_watertight else (closed(r['sol']) or k_)
    if mod in doorstretch.MODS and doorstretch.has(r['name']): m.export(f"work/w/raw/{r['name']}.stl"); export_step(r['sol'],f"work/w/raw/{r['name']}.step"); r['sol']=doorstretch.sol(r['name'],r['sol']); m=doorstretch.mesh(r['name'],m)
    m.export(f"{O}/{r['name']}.stl"); r['sol'].label=r['name']; export_step(r['sol'],f"{O}/{r['name']}.step")
    ok=r['sol'].is_valid if isinstance(r['sol'].is_valid,bool) else r['sol'].is_valid()
    if not(m.is_watertight and ok and len(m.faces)<20000): print('CHECK',r['name'],'closed',m.is_watertight,'solid',ok,'faces',len(m.faces))
    meta.append({k:r[k] for k in('name','title','area','side','color','material','level','source','option')}|dict(faces=len(m.faces),bodies=r['n'],min=m.bounds[0].round(1).tolist(),max=m.bounds[1].round(1).tolist()))
json.dump(meta,open(f'{O}/{mod}.json','w'),indent=1); print(mod,len(meta))
