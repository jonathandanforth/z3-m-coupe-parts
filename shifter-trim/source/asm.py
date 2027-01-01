import json,numpy as np
R='private/project/'
S=json.load(open('work/w/screws.json'))
o='''partdown 3
assembly "M Coupe shifter and window switch trims" {
  // Four versions side by side; only one is needed. The first stands in its console, with the leather strips beside it.
  use m = assembly("m_set.asm")
  use m_solid = assembly("m_solid_set.asm")
  use plain = assembly("plain_set.asm")
  use plain_solid = assembly("plain_solid_set.asm")
  use console = part("console_frame.part")
  use strip_driver = part("strip_left.part")
  use strip_passenger = part("strip_right.part")
'''
J='''  frame here = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  joint console_at = fixed(here, console.seat, same_way: true)
  joint strip_driver_at = fixed(here, strip_driver.seat, same_way: true)
  joint strip_passenger_at = fixed(here, strip_passenger.seat, same_way: true)
'''
for i,x in enumerate((330,560,790)):
    n=('m_solid','plain','plain_solid')[i]
    J+=f'  frame spot_{i+2} = place(origin: [{x} mm, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n  joint at_{i+2} = fixed(spot_{i+2}, {n}.trim.seat, same_way: true)\n'
c={}
info={}
for k,p,n in S:
    b={'trim':'trim_screw','strip_right':'strip_screw_p','strip_left':'strip_screw_d'}[k]; c[b]=c.get(b,0)+1; nm=f'{b}_{c[b]}'
    o+=f'  use {nm} = part("screw.part")\n'
    J+=f'  frame {nm}_spot = place(origin: [{p[0]:.2f} mm, {p[1]:.2f} mm, {p[2]:.2f} mm], z: [{n[0]:.5f}, {n[1]:.5f}, {n[2]:.5f}])\n  joint {nm}_at = fixed({nm}_spot, {nm}.seat, same_way: true)\n'
    if b!='trim_screw': J+=f"  fit {nm}_thread = threaded({nm}, {'strip_driver' if b[-1]=='d' else 'strip_passenger'})\n"
    info[nm]=[p[:3],n]
open(R+'main.asm.txt','w').write(o+J+'}\n'); json.dump(info,open('work/w/sinfo.json','w'))
