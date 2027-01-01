"""engine block: eight tapped holes for the mount arms; on the right a flat seat and two pads that carry the upper bolts"""
import sys; sys.path[:0]=['work']
from lo import lo
from armR import *
def go(src,out,cap=19600):
    b=trimesh.load(src);b.merge_vertices();g0=(len(b.faces),b.is_watertight,b.body_count,b.volume);LB=trimesh.Trimesh(L(np.asarray(b.vertices)),b.faces,process=False)
    if LB.volume<0: LB.invert()
    k=man(LB);o=np.array(OFFR);o2=np.array(OFF)
    cyq=lambda u,h,q0,q1,r,r2=None,n=24:M.Manifold.cylinder(q1-q0,r,r2 or r,n).transform(np.array([[0,1,0,u],[0,0,1,q0],[1,0,0,h]],float))
    # right: pads up to the plane of the arm for the two upper bolts, blended into the wall with a cone
    for u in(0,WR): k=k+(cyq(o[0]+u,o[2]+HR,o[1],-60,10.5,15))
    bx=lambda u0,u1,q0,q1,h0,h1:M.Manifold.cube([u1-u0,q1-q0,h1-h0]).translate([u0,q0,h0])
    # flat seat where the lower edge of the flange meets the crankcase
    k=k-bx(o[0]-12.5,o[0]+WR+12.5,o[1]-40,o[1],o[2]-12,o[2]+HR+14)
    for u in(0,WR):
        for h in(0,HR): k=k-cyq(o[0]+u,o[2]+h,o[1]-1,o[1]+21,4.05)
    for u,h in((0,0),(91,1),(90.7,44.4),(0,42)): k=k-cyq(o2[0]+u,o2[2]+h,o2[1]-21,o2[1]+6,4.05)
    # left pads faced flat at the plane of the arm
    for u,h in((0,0),(91,1),(90.7,44.4),(0,42)): k=k-cyq(o2[0]+u,o2[2]+h,o2[1],o2[1]+9,11.5)
    d=sorted(k.decompose(),key=lambda q:-q.volume());print('pieces',[round(q.volume()) for q in d][:4]);t=unman(d[0].as_original().simplify(.02));t=trimesh.Trimesh(CARV(t.vertices),t.faces,process=False)
    import pymeshlab as ml
    s=ml.MeshSet(verbose=False);s.add_mesh(ml.Mesh(np.asarray(t.vertices,float),np.asarray(t.faces)));s.meshing_decimation_quadric_edge_collapse(targetfacenum=cap,qualitythr=.3,preservenormal=True,preservetopology=True,planarquadric=True,planarweight=.001);m=s.current_mesh();t=trimesh.Trimesh(m.vertex_matrix(),m.face_matrix())
    if t.volume<0:t.invert()
    print(g0,'->',len(t.faces),t.is_watertight,t.volume);t.export(out)
if __name__=='__main__': go('project/w/d3/stl/engine-block.stl','project/w/s6/out/engine-block.stl')
