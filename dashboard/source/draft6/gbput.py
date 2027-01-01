import json,trimesh,glob
J=json.load(open('gb6/parts.json')); col={}
for n,p in J.items():
    m=trimesh.util.concatenate([trimesh.load(f) for f in sorted(glob.glob(f'gb6/{n}.*.stl'))]); k=n.replace('dash_','')
    if k=='cover_corner': continue
    m.export(f'n6/{k}.stl'); col[k]=p['col']; print(k,m.is_watertight,end='; ')
json.dump(col,open('gb6/col.json','w'))
