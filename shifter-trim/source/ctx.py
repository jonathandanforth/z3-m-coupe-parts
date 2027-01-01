import numpy as np, runpy, subprocess, json
runpy.run_path('work/w/mk2.py')
R='private/project/'
Y=np.array([-14,15,60,120,160,185,205,225,245,262,276,288,300,313.])
Z={1:[0.6,1.4,3.4,6.7,9.8,13.5,20,33,54,79,114,144.5,175,208],-1:[0.6,1.4,3.4,5.9,7.9,9.8,14,23.6,37,58,82,114,158,207]}
XI={1:[81.4,82.9,86.2,90.4,93.2,95.2,96.8,99.2,103.0,105.2,106.6,107,107.2,107.4],-1:[81.4,82.9,86.2,90.0,92.6,94,95,95.6,96.6,98.2,99.6,101,101.6,102]}
XO={1:[97,99.6,103.9,107.2,109.4,110.8,112,114,116.5,117.6,117.4,116.4,116,116],-1:[97,99.6,103.8,107,109,110,111.4,112.6,114.4,115.2,115.2,114.4,114,114]}
SK=np.array([58,60,64,68,72,74,76,76,72,66,58,50,42,34.])
FR={}
for s,n in((1,'right'),(-1,'left')):
    z=np.array(Z[s]);a=np.arctan2(np.gradient(z),np.gradient(Y)); a[0]=a[1]=np.arctan2(z[1]-z[0],Y[1]-Y[0]); a=np.convolve(np.r_[a[0],a,a[-1]],[.25,.5,.25],'valid')
    o=f'''partdown 3
part "Leather side strip, {"passenger's" if s>0 else "driver's"}" {{
  material "Leather" (density: 500 kg/m3)
  color "#1e1f22"
  bought
  designation "Already in the car: padded leather strip beside the trim"
  // rough: top line and width from the car's scan. How far it reaches down the side and its padding are estimates from a parts drawing.
'''
    for i,(y,zz,t,xi,xo,sk) in enumerate(zip(Y,z,a,XI[s],XO[s],SK)):
        xi+=.6
        # local x = outward, local y = up-normal, frame z = along path
        o+=f"  frame f{i} = place(origin: [{s*xi:.2f} mm, {y:.2f} mm, {zz:.2f} mm], z: [0, {s*-np.cos(t):.5f}, {s*-np.sin(t):.5f}], x: [{s}, 0, 0])\n" 
        w=max(xo-xi,12.8); th=7; e=.16*sk  # skirt leans out
        P=[(0,-th),(0,-1.6),(.5,-.5),(1.6,0),(w-6,0),(w-2.6,-.9),(w-.7,-2.9),(w,-6),(w+e*.5,-sk*.5),(w+e,-sk+2),(w+e-1.5,-sk),(w+e-th+1.5,-sk),(w+e-th,-sk+2),(w+e*.5-th,-sk*.5),(w-th,-th-3),(w-th-3,-th)]
        if i in(0,): P=[(x if x<w-9 else x,yy) for x,yy in P]
        o+=f"  sketch s{i} on f{i} {{ p = polygon(["+', '.join(f'[{x:.2f} mm, {q:.2f} mm]' for x,q in (P if s*1>0 else P)[::-1])+"]) }\n"
        FR[(s,i)]=(np.array([s*xi,y,zz]),t,w)
    o+='  body = loft(['+', '.join(f's{i}' for i in range(len(Y)))+'])\n'
    o+='  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1])\n}\n'
    open(R+f'strip_{n}.part.txt','w').write(o)
import pickle;pickle.dump(FR,open('work/w/FR.pkl','wb'))
open(R+'screw.part.txt','w').write('''partdown 3
part "Trim screw" {
  material "Steel"
  color "#8d9096"
  bought
  designation "Already in the car: oval-head screw with washer"
  // rough: length and head are for looks.
  sketch shank_plan on xy { s = circle(d: 3 mm) }
  shank = extrude(shank_plan, 8.5 mm)
  sketch head_plan on xy(-2.4 mm) { h = circle(d: 8 mm) }
  head = extrude(head_plan, 2.4 mm)
  soft = fillet(edges(head.bottom), 1.4 mm)
  sketch slot_plan on head.bottom { a = rect(4.2 mm, 0.9 mm) + rect(0.9 mm, 4.2 mm) }
  slot = cut(slot_plan, depth: 1.4 mm, up: true)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1])
}
'''.replace(', up: true',''))
