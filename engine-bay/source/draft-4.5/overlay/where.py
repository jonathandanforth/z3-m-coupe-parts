"""where.py a:b a:b ..: volume, box (engine coords) and thickness of overlaps of the new parts"""
import sys;A=sys.argv[1:];sys.argv=['x','zz']
exec(open('work/ovl45.py').read().split("sel=sys.argv")[0])
sys.path.insert(0,'work');from ef2 import W,Fw,Q,H
for p in A:
    a,b=p.split(':');k=g(a)^g(b)
    for d in sorted(k.decompose(),key=lambda x:-x.volume())[:3]:
        v=(np.array(d.to_mesh().vert_properties)[:,:3]-W(0.,0,0))@np.c_[Fw,Q,H];print(f'{a}:{b}',round(d.volume()/1e3,2),v.min(0).round(0),v.max(0).round(0),'thick',round(2*d.volume()/d.surface_area(),1))
