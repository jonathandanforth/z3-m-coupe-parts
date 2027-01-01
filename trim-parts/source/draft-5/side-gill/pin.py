import trimesh,glob,os,numpy as np,cadquery as cq
p='trim-parts/car/'; D=-1.7
a=trimesh.load(p+'tool_wheel_pin.stl'); a.apply_translation([D,0,0]); lo,hi=a.bounds
for f in sorted(glob.glob(p+'*.stl')):
    n=os.path.basename(f)
    if n.startswith(('tool_','tray_','jack_','side_flap','tie_','soundproof')) and n!='tool_wheel_pin.stl':
        m=trimesh.load(f); 
        if (m.bounds[0]<hi+1).all() and (m.bounds[1]>lo-1).all():
            x=a.intersection(m); print(n,'common',round(x.volume,2))
a.export('out/tool_wheel_pin.stl')
s=cq.importers.importStep(p+'tool_wheel_pin.step').val().moved(cq.Location(cq.Vector(D,0,0))); cq.exporters.export(cq.Workplane(obj=s),'out/tool_wheel_pin.step'); print('step',s.isValid(),len(s.Solids()),s.BoundingBox().xmin,a.bounds[0][0])
