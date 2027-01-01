import re,runpy
R='private/project/'
runpy.run_path('work/w/mk.py')
n=open(R+'trim.part.txt').read()
# ends of the switch pocket: same faces and ledges as the printed test piece that the switch clicked into
n=re.sub(r'  param lip = [^\n]*\n  param ledge_t = [^\n]*\n','',n)
n=n.replace("  // rough: depth and thickness are estimates.\n","")
i=n.index('  // Factory ledges: a thin lip across');j=n.index('  // Stronger switch mounts, in place')
def led(s):
    pg=lambda P:'polygon(['+', '.join(f'[{round(s*x,2)} mm, {y}]' for x,y in (P if s>0 else P[::-1]))+'])'
    return pg([(-6.6,'-ol - 0.8 mm'),(-4.55,'-ol + ledge'),(5.8,'-ol + ledge'),(5.8,'-ol - 0.8 mm')])+' + '+pg([(-6.6,'ol + 0.8 mm'),(5.8,'ol + 0.8 mm'),(5.8,'ol - ledge'),(-4.55,'ol - ledge')])
new='''  // Ends of the switch pocket: a ledge that the switch's end tabs sit on, with its spring clips gripping below.
  // why: the same end faces, ledge and clip room as a printed test piece that a real switch clicked into well. Don't change them without another test print.
  param face = 19.2 mm in 18.8..19.7 mm "Switch middle to each end wall, as in the test piece"
  param ledge = 1.25 mm in 0.8..2 mm "Ledge depth, as in the test piece"
  param ledge_t = 1.2 mm in 1..2 mm "Ledge thickness, as in the test piece"
  param ledge_top = 11.5 mm in 10.8..12.5 mm "Ledge below the trim's top, as in the test piece"
'''
n=n[:i]+new+n[j:]
n=n.replace('  let ol = s.open_l / 2\n','  let ol = face\n').replace('let seat_z = -s.sw_floor - 0.1 mm - play','let seat_z = -(ledge_top - 10.92 mm) - s.sw_floor - play')
for nm in('right','left'):
    n=n.replace(f"frame {nm}_ledge = place(origin: [{'' if nm=='right' else '-'}s.sw_x, s.sw_y, -s.sleeve_z]",f"frame {nm}_ledge = place(origin: [{'' if nm=='right' else '-'}s.sw_x, s.sw_y, -ledge_top - ledge_t]")
    k=n.index(f'  // Room below each ledge for the switch',n.index(f'  {nm}_floor = extrude'))
    n=n[:k]+f"""  sketch {nm}_ledge_plan on {nm}_ledge {{ ledges = {led(1 if nm=='right' else -1)} }}
  {nm}_ledges = extrude({nm}_ledge_plan, ledge_t)
"""+n[k:]
    n=n.replace(f"  {nm}_clip_rooms = cut({nm}_clip_plan, depth: 7 mm)\n",f"""  {nm}_clip_rooms = cut({nm}_clip_plan, depth: 7 mm)
  sketch {nm}_top_plan on {nm}_switch {{ r = rect(s.open_w, s.open_l, corner: 2.17 mm) }}
  {nm}_top = cut({nm}_top_plan, depth: 6 mm)
""")
n=n.replace('param wall_front = 6.6 mm in 4..6.8 mm "Mount wall, toward the dash"','param wall_front = 4.4 mm in 2.4..5 mm "Mount wall, toward the dash, above the console\'s ledge"').replace('param wall_rear = 8 mm in 4..10 mm','param wall_rear = 3.2 mm in 2.4..3.4 mm')
sl='''  // Slope at the front of both mounts.
  // why: the console's own ledge is screwed to the posts in front of the switches and ends just before them. The trim also has to tip up out of its rear pockets past that ledge.
  // rough: the ledge's place is measured from two photos of the console from below, good to about 1 to 2 mm. Down to there the wall stays inside the factory sleeve's own outline.
  frame right_side = place(origin: [s.sw_x, s.sw_y, 0], z: [cos(s.sw_turn), -sin(s.sw_turn), 0], x: [sin(s.sw_turn), cos(s.sw_turn), 0])
  frame left_side = place(origin: [-s.sw_x, s.sw_y, 0], z: [cos(s.sw_turn), sin(s.sw_turn), 0], x: [-sin(s.sw_turn), cos(s.sw_turn), 0])
'''
for nm in('right','left'):
    sl+=f"""  sketch {nm}_slope_plan on {nm}_side {{ p = polygon([[21.5 mm, -12.5 mm], [21 mm, -20 mm], [19.2 mm, -25.6 mm], [14.8 mm, -36 mm], [40 mm, -36 mm], [40 mm, -15.2 mm], [24.8 mm, -15.2 mm], [24.8 mm, -12.5 mm]]) }}
  {nm}_slope = cut({nm}_slope_plan, depth: 34 mm, both: true)
"""
# open the floor at the steel bracket's screw, and stay clear of the bracket itself
for sg in(1,-1):
    pg=lambda P:'polygon(['+', '.join(f'[{x*sg:g} mm, {y}]' for x,y in (P if sg>0 else P[::-1]))+'])'
    k=n.index('    outer = polygon(',n.index(('right' if sg>0 else 'left')+'_floor_plan'));e=n.index('\n',k)
    n=n[:k]+'    // why: a steel bracket is screwed to the console beside each switch. The gap leaves room for its screw head and a screwdriver.\n    outer = '+pg([(4,'-ol - wall_rear'),(9.6,'-ol - wall_rear'),(10.6,'-ol - wall_rear + 1 mm'),(10.6,'-12 mm'),(4,'-12 mm')])+' + '+pg([(8.2,'9.2 mm'),(10.6,'9.2 mm'),(10.6,'16.8 mm'),(8.4,'18.6 mm'),(8.2,'18.6 mm')])+n[e:]
n=n.replace('[13 mm, 9.2 mm], [13 mm, 16.5 mm]','[10.6 mm, 9.2 mm], [10.6 mm, 16.8 mm]').replace('[-13 mm, 16.5 mm], [-13 mm, 9.2 mm]','[-10.6 mm, 16.8 mm], [-10.6 mm, 9.2 mm]').replace('joined along the door side. The plug passes between them.','both standing on the mount\'s thick wall. The plug passes between them.')
k=n.index('  // Side rails: a step-down wall');n=n[:k]+sl+'\n'+n[k:]
# no sliver at the mounts' rear corner
n=n.replace('[12.4 mm, -ol - wall_rear], [12.4 mm, -ol]','[10.6 mm, -ol - wall_rear], [10.6 mm, -ol]').replace('[-12.4 mm, -ol], [-12.4 mm, -ol - wall_rear]','[-10.6 mm, -ol], [-10.6 mm, -ol - wall_rear]')
def seg(a,b):  # text from a up to b
    i=n.index(a);return i,n.index(b,i)
i0,i1=seg('  // Shifter opening: a wall drops','  // Factory sleeve around each window switch.')
opening=n[i0:i1]
k=opening.index('  slits = cut(slit_plan)\n'); 
# M: cut ring slits and windows again below the mounts' tops, so a mount never fills a ring clip's place
again='''  // The mounts must not fill the places of the ring's two nearest clips.
  sketch slit_again_plan on xy { across = repeat(rect(6.09 mm, 1.74 mm, corner: 0.33 mm), at: [[53.05 mm, 67.72 mm], [-53.05 mm, 67.72 mm]]) }
  slits_again = cut(slit_again_plan, depth: 14 mm)

'''
rails='  // Side rails: a step-down wall'
M=n.replace(rails,again+rails)
open(R+'trim.part.txt','w').write(M)
hole_params='''  // Boot delete: solid from side to side, with one round hole for the shift lever.
  // why: the user asked for this version solid except for the circle for the lever.
  // rough: the lever's throw is estimated, not measured. Move the lever through every gear before trusting the size.
  param lever_hole = 90 mm in 60..100 mm "Round hole for the shift lever"
  param hole_x = 3 mm in -10..15 mm "Hole center, from the middle"
  param hole_y = 113 mm in 100..126 mm "Hole center, from the rear seam"
  let rim = 3.2 mm
  let rib = 2.4 mm
  sketch ribs_plan on xy(-10.3 mm) {
    collar = circle(d: lever_hole + 2 * rim, center: [hole_x, hole_y])
    spokes = stroke([[-60 mm, 188 mm], [hole_x, hole_y], [58 mm, 188 mm]], width: rib) + stroke([[-56 mm, 52 mm], [hole_x, hole_y], [56 mm, 52 mm]], width: rib) + stroke([[-80.5 mm, hole_y], [80.5 mm, hole_y]], width: rib) + stroke([[hole_x, 17 mm], [hole_x, 191 mm]], width: rib)
    hoop = stroke([[-54 mm, 30 mm], [54 mm, 30 mm]], width: rib)
    under = collar + spokes + hoop
  }
  top_ribs = extrude(ribs_plan, 10.3 mm - t + 0.2 mm)
'''
hole_cut='''  sketch lever_plan on xy(6 mm) { o = circle(d: lever_hole, center: [hole_x, hole_y]) }
  lever_opening = cut(lever_plan, depth: 22 mm)
  sketch bead_plan on xy(-0.4 mm) { bead = circle(d: lever_hole + 2 * rim, center: [hole_x, hole_y]) - circle(d: lever_hole, center: [hole_x, hole_y]) }
  bead = extrude(bead_plan, 1.8 mm)
  soft_rim = fillet(edges(bead.top), 1.1 mm)

'''
fac='  // Factory sleeve around each window switch.'
j0=M.index('  // Shifter opening: a wall drops');j1=M.index(fac)
solid=(M[:j0]+hole_params+'\n'+M[j1:]).replace(again,hole_cut)
open(R+'trim_solid.part.txt','w').write(solid.replace('part "Shifter and window switch trim"','part "Trim, M, no shift boot"'))
# plain version
def plain(src,title):
    a=src.index('  // Button panel: lighter hole, five switch openings'); s=src[a:]
    fr=[l for l in s.split('\n') if l.strip().startswith('frame panel_') ]
    posts=re.search(r'  // The passenger side\'s post is shorter.*?(?=  sketch tube_plan)',s,re.S).group(0)
    ph=re.search(r'  sketch panel_post_holes.*?panel_holes = [^\n]*\n',s,re.S).group(0)
    new='''  // Upper slope: closed, with the lighter alone on the driver's side.
  // rough: read from one photo of a loose right-hand drive trim, mirrored. The slope itself lines up with the M trim's to about 2 mm.
'''+'\n'.join(fr)+'\n'+posts+ph+'''  let light = [-65.3 mm, 22.3 mm]
  sketch well_plan on panel_back { well = circle(d: 43.4 mm, center: light) }
  well = extrude(well_plan, 7.6 mm)
  sketch dish_plan on panel_over { dish = circle(d: 40.3 mm, center: light) }
  dish = cut(dish_plan, depth: 8.6 mm, draft: 9 deg)
  sketch lighter_plan on panel_over { lighter = circle(d: 27.2 mm, center: light) }
  lighter_hole = cut(lighter_plan, depth: 16 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1])
}
'''
    out=src[:a]+new
    # the cross rib at the fold would show in the bigger opening
    b0=out.index('  // Rib across the underside at the fold.');b1=out.index('  // Upper slope: closed')
    out=out[:b0]+out[b1:]
    return out.replace('part "Shifter and window switch trim"',f'part "{title}"').replace('// Shapes from photos of a new trim, 51 16 2 491 396.','// The plain version, without a button row. Outline, rails and switch places as on the M trim, which it matches in a photo to about 1 mm.')
P=plain(M,'Trim, plain')
j0=P.index('  // Shifter opening: a wall drops');j1=P.index(fac)
op='''  // Shifter opening: larger than on the M trim, with a wall down to a narrow flange that holds the boot's frame.
  // rough: from one photo, good to about 2 mm. How the frame clips in below the flange was not seen.
  let mouth = [[-54.9 mm, 26.6 mm], [54.3 mm, 26.6 mm], [71.9 mm, 199.3 mm], [-75.6 mm, 199.3 mm]]
  let step_line = [[-53.0 mm, 28.6 mm], [52.4 mm, 28.6 mm], [69.6 mm, 197.0 mm], [-73.3 mm, 197.0 mm]]
  let throat = [[-49.2 mm, 32.9 mm], [48.6 mm, 32.9 mm], [64.8 mm, 192.3 mm], [-68.4 mm, 192.3 mm]]
  sketch wall_plan on xy(-13.2 mm) { w = polygon([[-57.4 mm, 24.3 mm], [56.8 mm, 24.3 mm], [74.6 mm, 201.7 mm], [-78.3 mm, 201.7 mm]], corner: 34 mm) }
  boot_block = extrude(wall_plan, 13.2 mm - t + 0.2 mm)
  // The slope lifts off the wall's front edge there, so the wall follows it up.
  sketch fill_plan on xy(-4 mm) { f = polygon([[-10 mm, 196.2 mm], [40 mm, 196.2 mm], [40 mm, 201.2 mm], [-10 mm, 201.2 mm]]) }
  fill = extrude(fill_plan, 3.1 mm)
  sketch fill_2_plan on xy(-4.3 mm) { f = polygon([[34 mm, 195.6 mm], [63.4 mm, 192.4 mm], [60.6 mm, 196.6 mm], [54.6 mm, 199.9 mm], [46 mm, 201 mm], [34 mm, 201 mm]]) }
  fill_2 = extrude(fill_2_plan, 4.3 mm)

'''
op2='''  // The boot's frame sits in here, so nothing of the switch mounts may stand in it.
  sketch mouth_plan on xy(9 mm) { m = polygon(mouth, corner: 32 mm) }
  mouth_cut = cut(mouth_plan, depth: 18.2 mm)
  sketch step_plan on xy(9 mm) { m = polygon(step_line, corner: 30 mm) }
  step_cut = cut(step_plan, depth: 20 mm)
  sketch throat_plan on xy(9 mm) { m = polygon(throat, corner: 26 mm) }
  throat_cut = cut(throat_plan, depth: 60 mm)
  // Four gaps in the flange for the frame's clips.
  sketch gap_plan on xy(-9 mm) {
    gaps = polygon([[57.2 mm, 57.9 mm], [59.2 mm, 77.4 mm], [40 mm, 77.4 mm], [40 mm, 57.9 mm]]) + polygon([[65.8 mm, 142 mm], [67.6 mm, 159.5 mm], [50 mm, 159.5 mm], [50 mm, 142 mm]]) + polygon([[-58.4 mm, 57.9 mm], [-60.7 mm, 77.4 mm], [-40 mm, 77.4 mm], [-40 mm, 57.9 mm]]) + polygon([[-68.5 mm, 142 mm], [-70.6 mm, 159.5 mm], [-50 mm, 159.5 mm], [-50 mm, 142 mm]])
  }
  gaps = cut(gap_plan, depth: 11 mm)

'''
P=(P[:j0]+op+P[j1:]).replace(again,op2)
open(R+'plain.part.txt','w').write(P)
open(R+'plain_solid.part.txt','w').write(plain(solid,'Trim, plain, no shift boot'))
sets={'m_set':('M trim, as fitted','trim',['ring','gasket','boot','buttons']),'m_solid_set':('M trim, no shift boot','trim_solid',['buttons']),'plain_set':('Plain trim','plain',[]),'plain_solid_set':('Plain trim, no shift boot','plain_solid',[])}
for f,(t,p,x) in sets.items():
    a=f'partdown 3\nassembly "{t}" {{\n  use trim = part("{p}.part")\n'
    for q in x: a+=f'  use {q} = part("{q}.part")\n'
    a+='  use switch_right = assembly("switch_set.asm")\n  use switch_left = assembly("switch_set.asm")\n  use lever = part("shift_lever.part")\n  use knob = part("knob.part")\n'
    for q in x: a+=f'  joint {q}_at = fixed(trim.{"panel_face" if q=="buttons" else "seat"}, {q}.seat, same_way: true)\n'
    a+='''  joint lever_at = fixed(trim.lever_line, lever.seat, same_way: true)
  joint knob_at = fixed(trim.lever_line, knob.seat, same_way: true)
  joint right_at = fixed(trim.right_switch, switch_right.body.seat, same_way: true)
  joint left_at = fixed(trim.left_switch, switch_left.body.seat, same_way: true)
}
'''
    open(R+f+'.asm.txt','w').write(a)

z=open(R+'sizes.part.txt').read()
z=z.replace('param sleeve_out = 3.2 mm in 1.5..4 mm "Factory sleeve wall, door side"','param sleeve_out = 1.9 mm in 1.5..4 mm "Sleeve wall, door side"')
open(R+'sizes.part.txt','w').write(z)
