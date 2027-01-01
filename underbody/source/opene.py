import cadquery as cq,numpy as np; from build import tri
s=cq.Shape.importBrep('out/tyre_lettering_rear.brep'); m=tri(s,.3,.3); e=np.sort(m.edges,axis=1); u,c=np.unique(e,axis=0,return_counts=True); b=m.vertices[u[c!=2]].mean(1)-[746,2459,314]
print(len(b)); print([(b_.round(1).tolist(),round(np.degrees(np.arctan2(b_[1],b_[2]))%360,1),round(np.hypot(*b_[1:]),1)) for b_ in b[:12]])
