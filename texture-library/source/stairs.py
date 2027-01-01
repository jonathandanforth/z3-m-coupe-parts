"""What the printer can really draw: slice at 0.16 mm, drop anything thinner than one 0.42 mm line, stack the layers back up.
usage: stairs.py in.stl out.stl"""
import sys, trimesh, manifold3d as m3; sys.path.insert(0,'../texture-tiles/source'); import tiles
t = trimesh.load(sys.argv[1]); m = tiles.man(t.vertices, t.faces); z = .2; L = [m.slice(.1).extrude(.2)]; J = m3.JoinType.Round
while z < t.bounds[1][2]-.05:
    c = m.slice(z+.08).offset(-.2,J,2,16).offset(.2,J,2,16)
    if not c.is_empty(): L.append(c.simplify(.01).extrude(.161).translate([0,0,z]))
    z += .16
b = m3.Manifold.batch_boolean(L, m3.OpType.Add); tiles.stl(b, sys.argv[2]); print(sys.argv[1], b.num_tri())
