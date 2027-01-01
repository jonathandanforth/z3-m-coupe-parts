"""One plate, printed layer by layer, each tile with its own settings. Base settings come from the console lid 0.7.1 print file.
usage: make_print.py lid.3mf print_stl_dir out.3mf thumb.png"""
import sys, json, zipfile, re, glob, uuid, io, numpy as np, trimesh
from PIL import Image
VER = '0.1'
flat = dict(wall_loops=2, brim_type='no_brim'); up = dict(wall_loops=4, brim_type='outer_only', brim_width=5, seam_position='back')
F = lambda t, p: dict(fuzzy_skin_thickness=t, fuzzy_skin_point_distance=p)
OPT = {1:up, 2:up|F(.12,.4), 3:up|F(.3,.6), 4:up, 5:up,
 6:flat|dict(top_surface_pattern='monotonicline'), 7:flat|dict(ironing_type='top', ironing_flow='10%', ironing_spacing=.15, ironing_speed=30),
 8:flat|dict(top_surface_pattern='archimedeanchords'), 9:flat|dict(top_surface_pattern='hilbertcurve'), 10:flat, 11:flat, 12:flat, 13:flat}
PAINT = {2,3}
# x,y of each tile's middle; y of the sample face for the standing ones
POS = {6:(56,66),7:(104,66),8:(152,66),9:(200,66),10:(56,114),11:(104,114),12:(152,114),13:(200,114),
       1:(74,154),2:(128,154),3:(182,154),4:(101,190),5:(155,190)}
def build(lid, jobs, out, thumb, title):
    """jobs: (number, stl path, (x, y), per-object settings, paint fuzzy skin on the -Y face?)"""
    z0 = zipfile.ZipFile(lid); cfg = json.loads(z0.read('Metadata/project_settings.config'))
    ch = dict(enable_support='0', enable_prime_tower='0', brim_type='no_brim', brim_width='5', wall_loops='4', print_sequence='by layer', fuzzy_skin='none')
    cfg.update(ch)
    cfg['different_settings_to_system'][0] = 'brim_type;enable_prime_tower;fuzzy_skin;fuzzy_skin_point_distance;fuzzy_skin_thickness;sparse_infill_density;wall_loops'
    main = z0.read('3D/3dmodel.model').decode(); objhead = z0.read('3D/Objects/object_1.model').decode().split('<resources>')[0]
    head = main.split('<resources>')[0]
    Z = zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED, compresslevel=6)
    res, items, rels, ms, inst, asm = [], [], [], [], [], []
    for n, f, (x, y), opt, paint in jobs:
        m = trimesh.load(f); b = f.split('/')[-1][:-4]; name = ('Tile %d %s' % (n, b[4:].replace('_',' face '))) if b[0] == 't' else b[1:].replace('_',' ')
        c = m.bounds.mean(0); hz = m.extents[2]/2
        shift = np.array([x, y, 0.]) ; at = c+shift; at[2] = hz
        v = m.vertices-c; P = (m.face_normals[:,1]<-.02)&(abs(m.face_normals[:,2])<.3) if paint else np.zeros(len(m.faces),bool)
        vs = '\n'.join('<vertex x="%.5f" y="%.5f" z="%.5f"/>'%tuple(p) for p in v)
        ts = '\n'.join('<triangle v1="%d" v2="%d" v3="%d"%s/>'%(*t, ' paint_fuzzy_skin="4"' if q else '') for t,q in zip(m.faces,P))
        oid, pid = 100+n, n; U = lambda k: f'{k:08x}-81cb-4c03-9d28-80fed5dfa1dc'
        Z.writestr(f'3D/Objects/object_{n}.model', objhead+f'<resources>\n<object id="{pid}" p:UUID="{U(n<<16)}" type="model"><mesh><vertices>\n{vs}\n</vertices><triangles>\n{ts}\n</triangles></mesh></object>\n</resources>\n<build/>\n</model>')
        T = '1 0 0 0 1 0 0 0 1 '
        res.append(f'<object id="{oid}" p:UUID="{U(oid)}" type="model"><components><component p:path="/3D/Objects/object_{n}.model" objectid="{pid}" p:UUID="{U((n<<16)+1)}" transform="{T}0 0 0"/></components></object>')
        items.append(f'<item objectid="{oid}" p:UUID="{U((n<<16)+2)}" transform="{T}{at[0]:.5f} {at[1]:.5f} {at[2]:.5f}" printable="1"/>')
        rels.append(f'<Relationship Target="/3D/Objects/object_{n}.model" Id="rel-{n}" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>')
        o = ''.join(f'    <metadata key="{k}" value="{q}"/>\n' for k,q in opt.items())
        fc = len(m.faces)
        ms.append(f'  <object id="{oid}">\n    <metadata key="name" value="{name}"/>\n    <metadata key="extruder" value="1"/>\n{o}    <metadata face_count="{fc}"/>\n    <part id="{pid}" subtype="normal_part">\n      <metadata key="name" value="{name}"/>\n      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n      <metadata key="extruder" value="1"/>\n      <mesh_stat face_count="{fc}" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n    </part>\n  </object>\n')
        inst.append(f'    <model_instance>\n      <metadata key="object_id" value="{oid}"/>\n      <metadata key="instance_id" value="0"/>\n      <metadata key="identify_id" value="{200+n}"/>\n    </model_instance>\n')
        asm.append(f'   <assemble_item object_id="{oid}" instance_id="0" transform="{T}{at[0]:.5f} {at[1]:.5f} {at[2]:.5f}" offset="0 0 0" />\n')
        print(name, 'painted' if P.any() else '', P.sum(), at.round(2), opt)
    Z.writestr('3D/3dmodel.model', head+'<resources>\n'+'\n'.join(res)+f'\n</resources>\n<build p:UUID="{uuid.uuid4()}">\n'+'\n'.join(items)+'\n</build>\n</model>')
    Z.writestr('3D/_rels/3dmodel.model.rels', '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'+'\n'.join(rels)+'\n</Relationships>')
    Z.writestr('Metadata/project_settings.config', json.dumps(cfg, indent=4))
    Z.writestr('Metadata/model_settings.config', '<?xml version="1.0" encoding="UTF-8"?>\n<config>\n'+''.join(ms)+f'  <plate>\n    <metadata key="plater_id" value="1"/>\n    <metadata key="plater_name" value="{title}"/>\n    <metadata key="locked" value="false"/>\n    <metadata key="thumbnail_file" value="Metadata/plate_1.png"/>\n'+''.join(inst)+'  </plate>\n  <assemble>\n'+''.join(asm)+'  </assemble>\n</config>')
    im = Image.open(thumb).convert('RGB')
    for nm, s in (('plate_1',512),('plate_1_small',128)):
        b = io.BytesIO(); im.resize((s,s), Image.LANCZOS).save(b,'PNG'); Z.writestr(f'Metadata/{nm}.png', b.getvalue())
    for k in ('[Content_Types].xml','_rels/.rels','Metadata/slice_info.config'): Z.writestr(k, z0.read(k))
    Z.close()
if __name__ == '__main__':
    lid, d, out, thumb = sys.argv[1:5]
    build(lid, [(n, glob.glob(f'{d}/t{n:02d}_*.stl')[0], POS[n], OPT[n], n in PAINT) for n in range(1,14)], out, thumb, f'Texture tiles {VER}')
