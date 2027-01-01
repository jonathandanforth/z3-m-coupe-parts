"""parts in their own colors seen through the settled cameras, next to the photo: side.py photo out part..."""
import json,sys,mc,beside as B,cv2,numpy as np
D=json.load(open('overlay-check/cameras/right-rear-corner-3.json'))['cameras']
v,out,N=sys.argv[1],sys.argv[2],sys.argv[3:]; c=dict(D[v]); mc.J[v]=c
import os
if N[0].startswith('-'): allp=[os.path.basename(f)[:-4] for f in B.glob.glob('car/*.stl')]; sk=[a for a in allp if any(a.startswith(q) for q in N[0][1:].split(','))]; B.ren(v,'work/sd_%s.png'%v,skip=sk)
else: allp=[os.path.basename(f)[:-4] for f in B.glob.glob('car/*.stl')]; B.ren(v,'work/sd_%s.png'%v,only=[a for a in allp if any(a.startswith(q) for q in N)])
ph=cv2.resize(cv2.imread(f'project/w/ph/{v}o.png'),(1288,724),interpolation=cv2.INTER_AREA); ph=np.clip((ph/255.)**.6*262,0,255).astype(np.uint8); cv2.imwrite(out,np.hstack([ph,cv2.imread('work/sd_%s.png'%v)]))
