"""engine block for 4.6.6, from the block before 4.6.5: tapped holes and pads for both mount arms at the places read off the photos of a bare S52"""
import sys; sys.path[:0]=['work']
from armR import *
import mapL,mapR
def go(src,out,cap=19600):
    b=trimesh.load(src);b.merge_vertices();g0=(len(b.faces),b.is_watertight,b.body_count,b.volume);LB=trimesh.Trimesh(L(np.asarray(b.vertices)),b.faces,process=False)
    if LB.volume<0: LB.invert()
    k=man(LB);o=mapR.OFFN;o2=mapL.OFFL;W,HH=mapR.W,mapR.H
    cyq=lambda u,h,q0,q1,r,r2=None,n=32:M.Manifold.cylinder(q1-q0,r,r2 or r,n).transform(np.array([[0,1,0,u],[0,0,1,q0],[1,0,0,h]],float))
    for u in(0,W):
        for h in(0,HH): k=k+cyq(o[0]+u,o[2]+h,o[1],-70,10.8,15.5)          # right: four pads up to the plane of the arm
    for u,h in mapL.B1[:4]: k=k+cyq(o2[0]+u,o2[2]+h,70,o2[1],15.,10.8)        # left
    k=k-M.Manifold.cube([W+30,40,HH+30]).translate([o[0]-15,o[1]-40,o[2]-15])-M.Manifold.cube([140,40,72]).translate([o2[0]-30,o2[1],o2[2]-12])
    for u in(0,W):
        for h in(0,HH): k=k-cyq(o[0]+u,o[2]+h,o[1]-1,o[1]+20,4.05)
    for u,h in mapL.B1[:4]: k=k-cyq(o2[0]+u,o2[2]+h,o2[1]-20,o2[1]+6,4.05)
    d=sorted(k.decompose(),key=lambda q:-q.volume());print('pieces',[round(q.volume()) for q in d][:4]);t=unman(d[0].as_original().simplify(.02));t=trimesh.Trimesh(CARV(t.vertices),t.faces,process=False)
    import pymeshlab as ml
    s=ml.MeshSet(verbose=False);s.add_mesh(ml.Mesh(np.asarray(t.vertices,float),np.asarray(t.faces)))
    if len(t.faces)>cap: s.meshing_decimation_quadric_edge_collapse(targetfacenum=cap,qualitythr=.3,preservenormal=True,preservetopology=True,planarquadric=True,planarweight=.001)
    m=s.current_mesh();t=trimesh.Trimesh(m.vertex_matrix(),m.face_matrix())
    if t.volume<0:t.invert()
    print(g0,'->',len(t.faces),t.is_watertight,round(t.volume));t.export(out)
if __name__=='__main__':
    import os;os.makedirs('project/w/s6/out66',exist_ok=True);go('work/before465/stl/engine-block.stl','project/w/s6/out66/engine-block.stl')
