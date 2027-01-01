import sys; sys.argv=['x']
src=open('final.py').read(); exec(src[:src.index("trim('side_vent_left'")])
import trimesh
def ok(s,f='work/tv.stl'):
    BRepTools.Clean_s(s); BRepMesh_IncrementalMesh(s,.2,False,.18,True); w=StlAPI_Writer(); w.ASCIIMode=False; w.Write(s,f); m=trimesh.load(f); m.merge_vertices(digits_vertex=4); return m.is_watertight
v=S['side_vent_right'][0]; c=S['passenger_cover'][0]; print('raw',ok(v))
for d in((0,0,0),(0,.2,0),(.15,.1,.1),(0,-.3,.1),(-.2,.1,-.1)):
    t=gp_Trsf(); t.SetTranslation(gp_Vec(*map(float,d))); r=main(cut(mv(v,t),[c]),.03); print(d,len(r),[ok(x) for x in r],[BRepCheck_Analyzer(x).IsValid() for x in r],flush=True)
