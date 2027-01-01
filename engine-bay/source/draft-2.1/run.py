import trimesh,sys,time,importlib,traceback,os,pickle
from lib import *
import preg as reg
from multiprocessing import Pool
mods=['parts_scan','parts_photo','parts_box','parts_stand','parts_v2a','parts_v2b','parts_v2c','parts_v2d','parts_v2e','parts_v2f','parts_v2g','parts_v2h']
for m in mods:
    if os.path.exists(m+'.py'):importlib.import_module(m)
# first-draft parts that the photos showed to be something else, or that a better part replaces
for n in('right-reservoir','right-reservoir-cap','alarm-siren','round-plug','notice-plate-left','notice-plate-right','breather-hose','filter-cover'):reg.R.pop(n,None)
def lift(c,lo=46):
    v=[int(c[i:i+2],16) for i in(1,3,5)];m=max(v)
    return c if m>=lo+16 else '#'+''.join(f'{int(round(x*(lo+m*.38)/m)):02x}' for x in v)
for p in reg.R.values():p['color']=lift(p['color'])
os.makedirs('out',exist_ok=True)
from OCP.Interface import Interface_Static as IS
from OCP.STEPControl import STEPControl_Writer;STEPControl_Writer();IS.SetIVal_s('write.surfacecurve.mode',0)
def fix(f,cap=19000,dg=4):
    import manifold3d as M
    m=trimesh.load(f);m.merge_vertices(digits_vertex=dg);m.update_faces(m.nondegenerate_faces(height=1e-6));m.update_faces(m.unique_faces());m.remove_unreferenced_vertices()
    if not m.is_watertight or len(m.faces)>cap:
        me=M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));me.merge();k=M.Manifold(me)
        if k.status()==M.Error.NoError and k.num_tri():
            q=k.simplify(.004)
            if q.num_tri()>cap:
                import pyvista as pv
                g=q.to_mesh();d=pv.PolyData.from_regular_faces(np.array(g.vert_properties[:,:3],float),np.array(g.tri_verts)).decimate(1-(cap-500)/q.num_tri(),volume_preservation=True);d=trimesh.Trimesh(d.points,d.regular_faces)
                k2=M.Manifold(M.Mesh(np.asarray(d.vertices,'f4'),np.asarray(d.faces,'u4'))) if d.is_watertight else None
                if k2 is not None and k2.status()==M.Error.NoError and abs(k2.volume()/k.volume()-1)<.01:
                    d.export(f);return d
            for e in(.004,.01,.02,.04,.07,.1,.15,.2,.3,.4,.5,.65):
                q=k.simplify(e)
                if q.num_tri()<=cap:break
            g=q.to_mesh();m=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts,process=True)
    m.export(f);return m
CUT={'radiator':'radiator-crimp radiator-crimp~R','duct-bellows':'cable-duct','loom-bellows-front':'cable-duct','loom-bellows-rear':'cable-duct','air-meter':'air-meter-lid air-meter-plate','alternator-windings':'alternator','control-unit-cover':'relay-cover control-loom-bellows-outer','engine-plug-right':'diagnostic-connector','air-duct':'stock-airbox-front-half stock-airbox-panel-filter','expansion-tank':'radiator-end-tank~R','cowl-seal':'engine-loom','control-box-seal':'control-unit-box control-loom-bellows-outer duct-bellows','engine-loom-conduit':'intake-manifold','left-frame-rail':'rail-hose','intake-manifold-x':'','engine-block':'cylinder-head ac-compressor steering-pump oil-filter-housing oil-filter-cap intake-manifold crank-pulley timing-cover engine-fan','cylinder-head':'exhaust-manifold intake-manifold coil-cover valve-cover','valve-cover':'coil-cover','timing-cover':'valve-cover expansion-tank fan-shroud coil-cover','exhaust-manifold':'left-frame-rail~R valve-cover','control-unit-box':'control-unit-cover relay-cover secondary-air-pump','fan-shroud':'expansion-tank','radiator-end-tank':'radiator-latch upper-radiator-hose radiator-vent-fitting lower-radiator-hose','washer-tank':'washer-tank-cap expansion-tank','radiator-vent-hose':'','lower-radiator-hose':'engine-fan'}
def ori(w):
    from OCP.BRepLib import BRepLib as BL
    k=w.solids().vals()
    if len(k)==1 and len(w.vals())==1:
        if BL.OrientClosedSolid_s(k[0].wrapped):return cq.Workplane(obj=k[0])
    return w
def shape(n):
    w=ori(reg.R[n]['fn']())
    for c in CUT.get(n,'').split():
        q=ori(reg.R[c.split('~')[0]]['fn']())
        for x in (q.vals()):w=w.cut(cq.Workplane(obj=x.mirror('YZ') if '~R' in c else x))
    k=w.solids().vals()
    if len(k)>1:
        k.sort(key=lambda s:-s.Volume())
        if n in CUT and k[1].Volume()<.12*k[0].Volume():return cq.Workplane(obj=k[0])  # slivers left by a clearance cut
    return w
def go(n):
    t=time.time()
    try:
        w=shape(n);s=w.solids().vals() if len(w.vals())==1 else [x for v in w.vals() for x in v.Solids()]
        v=w.val();sh=s[0] if len(s)==1 else v
        from OCP.BRepLib import BRepLib as BL
        if len(s)==1:BL.OrientClosedSolid_s(sh.wrapped)
        ok=sh.isValid();cq.exporters.export(cq.Workplane(obj=sh),f'out/{n}.step',opt={'write_pcurves':False})
        m=None;import hlp
        if n in hlp.MESH:
            m=hlp.MESH[n];m.export(f'out/{n}.stl');m=trimesh.load(f'out/{n}.stl');assert m.is_watertight and abs(m.volume/sh.Volume()-1)<.03,(m.is_watertight,m.volume,sh.Volume())
        for tol,ang,rel in () if m is not None else((.1,.25,0),(.08,.22,0),(.2,.25,0),(.06,.17,0),(.3,.3,0),(.15,.22,1),(.12,.2,1),(.2,.25,1),(.05,.12,1)):
            sh.exportStl(f'out/{n}.stl',tol,ang,False,bool(rel))
            import shutil;shutil.copy(f'out/{n}.stl',f'/tmp/raw_{n}.stl')
            for dg in(4,3,2):
                shutil.copy(f'/tmp/raw_{n}.stl',f'out/{n}.stl')
                try:q=fix(f'out/{n}.stl',dg=dg)
                except Exception as e:continue
                if q.is_watertight and abs(q.volume/sh.Volume()-1)<.03:m=q;break
            if m is not None:break
        if m is None and n in reg.preg_pieces:
            import manifold3d as M
            def mf(x,i):
                f=f'/tmp/pc_{n}_{i}.stl';x.exportStl(f,.1,.2,False,False);q=fix(f);return M.Manifold(M.Mesh(np.asarray(q.vertices,'f4'),np.asarray(q.faces,'u4')))
            X=reg.preg_pieces[n]();X,Y=X if isinstance(X,tuple) else (X,[]);U=M.Manifold()
            for i,x in enumerate(X):U+=mf(x,i)
            for i,x in enumerate(Y):U-=mf(x,f'c{i}')
            g=U.simplify(.01).to_mesh();m=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);m.export(f'out/{n}.stl');m=fix(f'out/{n}.stl');print(n,'mesh/step volume',m.volume/sh.Volume())
        if m is None:os.remove(f'out/{n}.stl')
        assert m is not None,'no closed mesh'
        bb=m.bounds.round().astype(int).tolist()
        fl='' if (len(s)==1 and ok and m.is_watertight and len(m.faces)<20000) else '  <<<<'
        return f'{n:26s} solids {len(s)} valid {ok} tight {m.is_watertight} tri {len(m.faces)} vol {sh.Volume()/1e3:.1f} {bb} {time.time()-t:.0f}s{fl}'
    except Exception as e:return f'{n:26s} FAIL {traceback.format_exc()[-400:]}  <<<<'
if __name__=='__main__':
    ns=sys.argv[1:] or list(reg.R)
    ns=[n for k in ns for n in reg.R if n==k or (k.endswith('*') and n.startswith(k[:-1])) or (k.startswith('@') and reg.R[n]['fn'].__module__==k[1:])]
    with Pool(4) as p:
        for l in p.imap_unordered(go,ns):print(l,flush=True)
