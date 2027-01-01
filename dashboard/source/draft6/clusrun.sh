cd project/dash
v/bin/python clus6.py > clus6.log 2>&1; for f in instrument_cluster instrument_tunnel cluster_lens; do cp n6/$f.stl n6/${f}0.stl; done
v/bin/python gbx/clus6b.py > clus6b.log 2>&1; rm -rf cb60; v/bin/python gbx/ears6.py > ears6.log 2>&1
v/bin/python - <<'P'
import trimesh,glob,os,re,collections
G=collections.defaultdict(list)
for f in glob.glob('cb6/*.stl'): G[re.sub(r'\.\d+$','',os.path.basename(f)[:-4])].append(f)
for k,L in G.items(): trimesh.util.concatenate([trimesh.load(f) for f in L]).export(f'n6/{k}.stl')
P
rm -f n6/*0.stl; echo done >> ears6.log
