import json,trimesh,numpy as np
I=json.load(open('info.json')); S={n:(o,v) for n,o,v in I['screws']}; T=I['T']
lo=trimesh.load('lower.stl'); ar=trimesh.load('arm.stl')
th={'in':T,'mid':T,'out':T,'top':T-2.2,'arm':T-2.2*(398-380)/50}
def fr(n,k):   # washer sits on the wheel side
    o,v=S[k]; o=np.array(o)-np.array(v)*th[k]/2; return f"  frame {n} = place(origin: [{o[0]:.3f} mm, {o[1]:.3f} mm, {o[2]:.3f} mm], z: [{-v[0]:.5f}, {-v[1]:.5f}, {-v[2]:.5f}], x: [1, 0, 0])\n"
mat='  material "TPU 68D" (density: 1260 kg/m3, modulus: 100 MPa, yield: 10 MPa, ultimate: 22 MPa)\n  color "#26272a"\n  made by print(walls: 5, infill: 100)\n'
def part(f,title,note,m,frames,down):
    d_=down; p_=m.vertices[(m.vertices@np.array(d_)).argmax()]; open(f'proj/{f}.part.txt','w').write(f'partdown 3\npart "{title}" {{\n  // rough: {note}\n{mat}  shape = import("{f}.stl")\n  frame print_bed = place(origin: [{p_[0]:.2f} mm, {p_[1]:.2f} mm, {p_[2]:.2f} mm], z: [{d_[0]}, {d_[1]}, {d_[2]}])\n  frame mount = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n{frames}}}\n')
note="traced from photos of the original pair and fitted to phone scans of the left arch, good to about 5 mm."
part('flap_lower','Rear mud flap, lower piece',note,lo,fr('screw_in','in')+fr('screw_mid','mid')+fr('screw_out','out'),[-0.754,0.633,0.174])
part('flap_arm','Rear mud flap, arm',note+' Glued over the lower piece.',ar,fr('screw_top','top')+fr('screw_arm','arm'),[0.15,-0.853,0.5])
A='partdown 3\nassembly "M Coupe rear mud flaps, curved" {\n  // The axes are the car\'s: x to its left, y to the rear, z up from the ground, zero under the front axle.\n'
for s,m in(('left',''),('right',', mirror: yz')): A+=f'  use {s}_flap = part("flap_lower.part"{m})\n  use {s}_arm = part("flap_arm.part"{m})\n'+''.join(f'  use {s}_screw_{k} = part("screw.part")\n' for k in('in','mid','out','arm','top'))
A+=''.join(f'  use {n} = part("{n}.part")\n' for n in('car_body','car_wall','car_lamps','car_tires','car_rims','car_tips'))
A+='  frame car = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n  frame car_r = place(origin: [0, 0, 0], z: [0, 0, 1], x: [-1, 0, 0])\n'
for s in('left','right'):
    c='car' if s=='left' else 'car_r'; A+=f'  joint {s}_on = fixed({c}, {s}_flap.mount, same_way: true)\n  joint {s}_arm_on = fixed({s}_flap.mount, {s}_arm.mount, same_way: true)\n'
    for k in('in','mid','out','arm','top'): A+=f'  joint {s[0]}s_{k} = fixed({s}_{"arm" if k in("arm","top") else "flap"}.screw_{k}, {s}_screw_{k}.under, same_way: true)\n'
A+='  joint wheels = revolute(car_body.axle, car_rims.axle, same_way: true)\n  joint tires_on = fixed(car_rims.axle, car_tires.axle, same_way: true)\n}\n'
open('proj/main.asm.txt','w').write(A)
t=json.load(open('proj/try_it.tab.txt')); t['design']['flexible']=['car_wall','car_tires','car_rims','car_body','left_arm','left_screw_in','left_screw_mid','left_screw_out','left_screw_arm','left_screw_top']; json.dump(t,open('proj/try_it.tab.txt','w'),indent=1)
json.dump({"title":"Rebuild the rear flaps from photos of the originals","reason":"Photos of a genuine set showed a thin molded shell with a longer arm."},open('proj/change.json','w'))

pt=lambda k,d:[round(float(a+b*d),2) for a,b in zip(*S[k])]
q=lambda p:[f"{a} mm" for a in p]
M=lo; ray=M.ray.intersects_location([[745,2700,150]],[[0,1.,0]],multiple_hits=False)[0][0]; print('push at',ray)
t={"title":"Slush and wind","format":"5.159","target":2,"maxDeflection":"40 mm","body":"left_flap","inputs":["20 N"],"loadDuration":0,"down":[0,0,-1],
"allowances":[{"name":"warm day and printed layers","strength":0.7,"stiffness":0.7}],
"clamps":[{"name":n,"faces":[q(pt(k,T/2+I['GAP']-.4)[:3])]} for n,k in (("Inner screw","in"),("Middle screw","mid"),("Outer screw","out"))],
"forces":[{"name":"Slush","spot":q([float(v) for v in ray.round(2)]),"force":[0,"20 N",0]}]}
for c,k in zip(t["clamps"],("in","mid","out")):   # a point well inside the largest flat triangle of the pad
    o,v=S[k]; o=np.array(o); v=np.array(v); C_=lo.triangles_center; d=C_-o; h=d@v; rr=np.linalg.norm(d-np.outer(h,v),axis=1); m=(lo.face_normals@v>.9995)&(abs(h-(T/2+I['GAP']-.2))<.05)&(rr<8.6)
    tr=lo.triangles[m]; e=np.linalg.norm(tr-np.roll(tr,1,1),axis=2); inr=2*lo.area_faces[m]/e.sum(1); p=C_[m][inr.argmax()]; print(k,m.sum(),'flat mm2',round(lo.area_faces[m].sum()),'inradius',inr.max().round(2)); c["faces"]=[q([round(float(a),3) for a in p])]
for k,(n,o,v) in enumerate(I['rests']): t['clamps'].append({'name':f'Pad {k+1} against the arch','rests':True,'faces':[q([round(float(a+b*(T/2+I['GAP']-.2)),3) for a,b in zip(o,v)])]})
json.dump(t,open('proj/slush_and_wind.test.txt','w'),indent=1)
