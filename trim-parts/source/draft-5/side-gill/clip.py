import cadquery as cq, pickle
V=cq.Vector
def clip_local():
    "flat folded spring clip 51132495559, from the catalog drawing. Local: u along the gill, v across, h away from the post. sheet 0.7"
    t=.7; w=cq.Workplane('XY').moveTo(8.9,3.5).lineTo(8.9,1.25).threePointArc((8.65,.65),(8.05,.4)).lineTo(-6.9,.4).threePointArc((-8.95,2.5),(-6.9,4.6)).threePointArc((1.5,5.15),(9.3,4.55)).wire().val()
    o=w.offset2D(t/2,'arc')[0]; s=cq.Solid.extrudeLinear(o,[],V(0,0,12)).moved(cq.Location(V(0,0,-6)))
    # window in the upper leaf with a tongue pressed down out of it, teeth along one edge
    win=cq.Solid.makeBox(9.5,3,5.6,V(-2.5,3.7,-2.8)); s=s.cut(win)
    tg=cq.Workplane('XY').polyline([(-3.4,4.75),(3.2,1.9),(4.6,2.1),(4.5,2.75),(3.4,2.6),(-3.1,5.35)]).close().extrude(4.6).val().moved(cq.Location(V(0,0,-2.3)))
    taper=cq.Workplane('XZ').polyline([(-4,-2.3),(-4,2.3),(5,1.3),(5,-1.3)]).close().extrude(20,both=True).val(); s=s.fuse(tg.intersect(taper))
    for u in(-4.5,-1.,2.5): s=s.cut(cq.Workplane('XZ').polyline([(u,6.2),(u+1.3,6.2),(u+1.3,4.6)]).close().extrude(-20).val().intersect(cq.Solid.makeBox(40,3,40,V(-20,3.7,-20))))
    # stub through the slot in the post's plate, with a foot that holds under it
    st=cq.Solid.makeBox(4.4,2.95,3.6,V(-2.2,-2.35-.25,-1.8)); ft=cq.Solid.makeBox(4.4,.7,7.0,V(-2.2,-3.0,-3.5)); s=s.fuse(st,ft)
    v=s.Solids(); assert len(v)==1 and v[0].isValid(),(len(v),); return v[0]
def place(c,xe,y,zs):
    # u to +y, h to -x, v = u x h direction: (+y) x (-x) = +z
    return c.moved(cq.Location(cq.Plane(origin=(xe-.05,y,zs),xDir=(0,1,0),normal=(0,0,1)))) 
if __name__=='__main__':
    c=clip_local(); ps=pickle.load(open('ps.pkl','rb'))['ps']; b=cq.Shape.importBrep('body.brep').Solids()[0]
    print(c.Volume(),c.BoundingBox().xlen,c.BoundingBox().ylen,c.BoundingBox().zlen)
    for k,(xe,y,zs,sg) in ps: q=place(c,xe,y,zs); q.exportBrep(f'clip_{k}.brep'); bb=q.BoundingBox(); print(k,round(xe-bb.xmin,1),'clear of the body, mm3:',round(sum(x.Volume() for x in q.intersect(b).Solids()),2))
    c.exportBrep('clip.brep')
