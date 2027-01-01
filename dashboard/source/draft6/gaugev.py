from t3 import *; import cv2,numpy as np,glob,csv
C={r['name']:r['color'] for r in csv.DictReader(open('interior/parts.csv'))}
A=[]; B=None
for n in('gauge_panel','gauge_rings','gauges','gauge_markings','gauge_needles','gauge_hubs'):
    s=trimesh.load(f'interior/stl/{n}.stl'); print(n,s.bounds.round(1).tolist()); A.append(actor(s.vertices,s.faces,C[n].lstrip('#')))
    if n=='gauge_rings': r=s
s=trimesh.load('interior/stl/gauges.stl'); c=s.bounds.mean(0)
cv2.imwrite('work/gb/gv.png',shot(A,((c[0]-0,c[1]+520,c[2]+300),tuple(c),(0,0,1)),(1600,760),fov=22)[...,::-1])
