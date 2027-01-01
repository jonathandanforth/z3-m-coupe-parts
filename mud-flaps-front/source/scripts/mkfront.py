import json,trimesh,numpy as np,shutil
I=json.load(open('finfo.json')); T=I['T']; G=I['GAP']; S={n:(np.array(o),v) for n,o,v in I['items']}; R3='/tmp/w/r3/proj/'
for f in('screw.part','car_tires.part','car_rims.part','car_wall.part','car_body.part'):
    s=open(R3+f+'.txt').read().replace('2459 mm, 314 mm','0 mm, 317 mm').replace('Bumper end wall','Arch plastic behind the wheel').replace('smoothed from a phone scan of the left arch, about 5 mm uncertain, and mirrored for the right. What lies behind it isn\'t known.','placed from the car model and a phone scan of the whole car, about 10 mm uncertain. What lies behind it is not known.'); open(f'proj/{f}.txt','w').write(s)
shutil.copy(R3+'printer.txt','proj/'); 
M=trimesh.load('front_whole.stl'); d=np.array([.72,-.604,.342]); p=M.vertices[(M.vertices@d).argmax()]
def fr(n,k):
    o,v=S[k]; v=np.array(v); o=o-v*T/2; return f"  frame {n} = place(origin: [{o[0]:.3f} mm, {o[1]:.3f} mm, {o[2]:.3f} mm], z: [{-v[0]:.5f}, {-v[1]:.5f}, {-v[2]:.5f}], x: [1, 0, 0])\n"
from math import atan2
import re
src=open('front.py').read(); zk=eval(re.search(r'zk=np.array\((.*?)\);',src)[1]); yk=eval(re.search(r'yk=np.array\((.*?)\);',src)[1])
from scipy.ndimage import gaussian_filter1d
zl=np.arange(80,460.); yl=gaussian_filter1d(np.interp(zl,zk,yk),12); wy=lambda z:float(np.interp(z,zl,yl))
def cf(n,k):   # clip: its own x points outward, y rearward through the web, z up the flap
    c,(w,h)=S['win_'+k]; b=c[2]; sl=(wy(b+4)-wy(b-4))/8; up=np.array([0,sl,1.]); up/=np.linalg.norm(up); x0=c[0]+w/2+2.2; return f"  frame {n} = place(origin: [{x0:.3f} mm, {c[1]:.3f} mm, {b:.3f} mm], z: [0, {up[1]:.5f}, {up[2]:.5f}], x: [1, 0, 0])\n"
open('proj/flap_front.part.txt','w').write(f'''partdown 3
part "Front mud flap" {{
  // rough: traced from photos of the original pair, sized by how the matching rear pair fits the scanned arch, and set against the car model. Good to about 10 mm.
  material "TPU 68D" (density: 1260 kg/m3, modulus: 100 MPa, yield: 10 MPa, ultimate: 22 MPa)
  color "#26272a"
  made by print(walls: 5, infill: 100)
  shape = import("flap_front.stl")
  frame print_bed = place(origin: [{p[0]:.2f} mm, {p[1]:.2f} mm, {p[2]:.2f} mm], z: [{d[0]}, {d[1]}, {d[2]}])
  frame mount = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
{fr('screw_web','web')}{fr('screw_arm','arm')}{cf('clip_low','low')}{cf('clip_high','high')}}}
''')
open('proj/clip_pad.part.txt','w').write('''partdown 3
part "Clip pad" {
  // rough: sized from photos of the original. The slot takes the spring.
  material "TPU 68D" (density: 1260 kg/m3, modulus: 100 MPa, yield: 10 MPa, ultimate: 22 MPa)
  color "#6d7278"
  made by print(walls: 3, infill: 100)
  shape = import("clip_pad.stl")
  frame print_bed = place(origin: [3.75 mm, -8.4 mm, 0], z: [0, -1, 0], x: [1, 0, 0])
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
''')
open('proj/clip_spring.part.txt','w').write('''partdown 3
part "Clip spring, two fingers" {
  // rough: shape from photos of the original. Its thickness and the way it grips the car are guesses.
  material "Spring steel" (density: 7850 kg/m3, modulus: 205 GPa, yield: 1100 MPa)
  color "#b8a98c"
  bought
  designation "Spring steel strip 0.8 mm x 18 mm, bent and slit"
  shape = import("clip_spring.stl")
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
''')
A='partdown 3\nassembly "M Coupe front mud flaps" {\n  // The axes are the car\'s: x to its left, y to the rear, z up from the ground, zero under the front axle.\n'
for s,m in(('left',''),('right',', mirror: yz')): A+=f'  use {s}_flap = part("flap_front.part"{m})\n'+''.join(f'  use {s}_screw_{k} = part("screw.part")\n' for k in('web','arm'))+''.join(f'  use {s}_{t}_{k} = part("clip_{t}.part"{m})\n' for k in('low','high') for t in('pad','spring'))
A+=''.join(f'  use {n} = part("{n}.part")\n' for n in('car_body','car_wall','car_tires','car_rims'))
A+='  frame car = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n  frame car_r = place(origin: [0, 0, 0], z: [0, 0, 1], x: [-1, 0, 0])\n'
for s in('left','right'):
    A+=f'  joint {s}_on = fixed({"car" if s=="left" else "car_r"}, {s}_flap.mount, same_way: true)\n'
    for k in('web','arm'): A+=f'  joint {s[0]}s_{k} = fixed({s}_flap.screw_{k}, {s}_screw_{k}.under, same_way: true)\n'
    for k in('low','high'):
        for t in('pad','spring'): A+=f'  joint {s[0]}c_{t}_{k} = fixed({s}_flap.clip_{k}, {s}_{t}_{k}.seat, same_way: true)\n'
A+='  joint wheels = revolute(car_body.axle, car_rims.axle, same_way: true)\n  joint tires_on = fixed(car_rims.axle, car_tires.axle, same_way: true)\n}\n'
open('proj/main.asm.txt','w').write(A)
t=json.load(open(R3+'try_it.tab.txt')); mv=lambda v:f"{float(v.split()[0])-2429:g} mm"; mx=lambda v:f"{float(v.split()[0])-38:g} mm"
for q in t['props']['slush']['shapes']: q['tube']=[[mx(a),mv(b),c] for a,b,c in q['tube']]
t['camera']['at']=['700 mm','270 mm','250 mm']; del t['design']['standIns']['car_lamps'],t['design']['standIns']['car_tips']; L='left_'; t['design']['flexible']=['car_wall','car_tires','car_rims','car_body']+[L+k for k in('screw_web','screw_arm','pad_low','pad_high','spring_low','spring_high')]; json.dump(t,open('proj/try_it.tab.txt','w'),indent=1)
json.dump({"v":1,"title":"M Coupe front mud flaps","units":"metric","up":"z","couldInjure":True,"risks":[],"suggest":[{"title":"Try it","about":"Spin the wheel in front of the flap"},{"title":"Build it","about":"Trial fit, print in TPU, screw on"}]},open('proj/design.json','w'))
ray=M.ray.intersects_location([[728,250,142]],[[0,1.,0]],multiple_hits=False)[0][0]; q=lambda p:[f"{round(float(a),3)} mm" for a in p]
off=T/2+G-.2; C=[]
for n,k in(("Web screw","web"),("Arm screw","arm")): o,v=S[k]; C.append({"name":n,"faces":[q(o+np.array(v)*off+np.array([5.6,0,0]))]})
for n,k in(("Inner pad against the arch","r1"),("Outer pad against the arch","r2")): o,v=S[k]; C.append({"name":n,"rests":True,"faces":[q(o+np.array(v)*off)]})
json.dump({"title":"Slush and wind","format":"5.159","target":2,"maxDeflection":"40 mm","body":"left_flap","inputs":["20 N"],"loadDuration":0,"down":[0,0,-1],"allowances":[{"name":"warm day and printed layers","strength":.7,"stiffness":.7}],"clamps":C,"forces":[{"name":"Slush","spot":q(ray),"force":[0,"20 N",0]}]},open('proj/slush_and_wind.test.txt','w'),indent=1)
