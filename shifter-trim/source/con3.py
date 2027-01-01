import trimesh,numpy as np
import manifold3d as mf
def M(p):
    m=trimesh.load(p);m.merge_vertices();return mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
L={n:M(f'con/{n}.stl') for n in('console_body','console_stiffeners','console_rail_stitching','console_side_panel','console_side_panel_right','console_side_panel_caps','shift_dust_boot','shift_lever','tunnel_carpet','handbrake_boot_pan')}
for p in('trim','plain','trim_solid','plain_solid'):
    t=M(f'out/{p}.stl'); print(p,t.status(),round(t.volume()))
    for n,m in L.items():
        x=t^m
        for c in x.decompose():
            if c.volume()>1: b=c.bounding_box();print('  ',n,round(c.volume()),[round(v,1) for v in b])
