import re,sys
L,P=sys.argv[1:3]
s=open(L+'/lid.part.txt').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r('part "Console lid"','part "Front armrest base"')
r('  color "#5c5f63"','  color "#3f4246"')
a=s.index('  param rear_h'); b=s.index('  // rough: the original lid')
s=s[:a]+'  param base_h: length = 26 in 24..32 "Height of the base under the pad"\n  param top_t: length = 4 in 3..6 "Thickness of the top plate"\n'+s[b:]
a=s.index('  // rough: the original lid'); b=s.index('  param corner_rear')
s=s[:a]+s[b:]
a=s.index('  let crease'); b=s.index('  // The block that the lid')
s=s[:a]+'  let hgt = formula(x, is: base_h + 0 * x)\n\n'+s[b:]
r('body = extrude(footprint, 36, draft: 2.5 deg)','body = extrude(footprint, base_h, draft: 2.5 deg)')
a=s.index('  // The crowned top'); b=s.index('  // Hollow, open')
s=s[:a]+s[b:]
r('hollow = shell(open: body.bottom, wall: wall)','hollow = shell(open: body.bottom, wall: wall, except: [[body.top, top_t]])')
r('let under = formula(x, y, is: hgt(x) - 1.4 - 1.8 * (y / 42) * (y / 42))','let under = formula(x, y, is: hgt(x) - 1.4 + 0 * y)')
r('path([-far, 0], line([far, 0]), line([far, end_z(x)]), arc([-far, end_z(x)], through: [0, under(x, 0)]))','polygon([[-far, 0], [far, 0], [far, end_z(x)], [-far, end_z(x)]])')
r('polygon([[31.6, 26.5], [39.5, 18.8], [39.5, 26.5]])','polygon([[31.6, base_h - 1], [39.5, 17.3], [39.5, base_h - 1]])')
s=s.replace("  // why: a printed frame of 229 rubbed","  // The hinge, latch and outline are those of the printed console lid, so its test fit carries over.\n  // why: a printed frame of 229 rubbed")
s=s.replace('rib_t: length = 5 in','rib_t: length = 7 in').replace('mid_t: length = 6.5 in','mid_t: length = 7 in').replace('rib_h: length = 16 in 4..16','rib_h: length = 20 in 4..21').replace('made by print(walls: 9, infill: 40)','made by print(walls: 9, infill: 100)')
s=s.replace('  // Room for the rod and its sleeve under the ribs','''  // why: the old lid hung on its thin rod along this side, and an arm's weight broke the test model there. This heel passes the rod and stands on the console instead. It is round about the rod, so it rolls clear as the pad opens.
  param heel_r: length = 8.5 in 7..9.5 "Heel radius around the rod"
  sketch heel_plan on yz(-85) { outline = (circle(r: heel_r, center: [rod_y, rod_up]) + rect(9, base_h - 1 - rod_up, center: [rod_y + 4.5, (base_h - 1 + rod_up) / 2])) & rect(3.6, base_h - 1, center: [rod_y + 5, (base_h - 1) / 2]) }
  heel = extrude(heel_plan, 167)

  // Room for the rod and its sleeve under the ribs''')
s=s.replace('  frame hinge =','''  // Screws come up through the top plate into the pad's core, so the pad lifts off for wrapping
  let pad_screws = [[-84, 12], [-84, -20], [-35.5, 16], [-35.5, -22], [31.5, 16], [31.5, -22], [81, 12], [81, -20]]
  pad_holes = hole(body.top, at: pad_screws, d: 4.4)

  frame pad_seat = place(origin: [0, 0, base_h], z: [0, 0, 1], x: [1, 0, 0])
  frame hinge =''')
open(P+'/front_base.part.txt','w').write(s)
for f in('rod','ring'):
    t=open(f'{L}/{f}.part.txt').read().replace('use lid = part("lid.part")','use lid = part("front_base.part")'); open(f'{P}/{f}.part.txt','w').write(t)
W=lambda n,t: open(f'{P}/{n}.part.txt','w').write('partdown 2\n'+t.strip()+'\n')

W('sizes','''
part "Shared sizes" {
  // Every part reads its main sizes from here, so that the pads, base and hinge always agree.
  param pad_w: length = 81.6 in 76..84 "Width over the leather"
  param front_top: length = 38.5 in 34..60 "Height of the front pad"
  param rear_top: length = 48.5 in 42..75 "Height of the rear pad"
  param leather: length = 1.2 in 0.8..2 "Leather thickness"
  param foam: length = 6 in 3..12 "Foam thickness on top"
  param foam_side: length = 2 in 1..4 "Foam thickness at the sides"
  param edge_r: length = 8 in 5..12 "Rounding of the leather edge"
  param front_len: length = 223.6 in 200..240 "Front pad length"
  param front_mid: length = -0.7 in -5..5 "Middle of the front pad"
  param front_seam: length = 26 in 24..32 "Where the front leather starts"
  // rough: read from one photo of the closed cupholder lid, give or take 10.
  param rear_start: length = 115.5 in 112..120 "Where the rear housing starts"
  param rear_len: length = 174.5 in 150..200 "Rear housing length"
  param deck_h: length = 21 in 16..32 "Height of the cupholder rim"
  param rear_seam: length = 29 in 22..36 "Where the rear leather starts"
  param hinge_x: length = 121.5 in 118..128 "Hinge position along the car"
  param pin_d: length = 4 in 3..6 "Hinge pin diameter"
  param barrel_d: length = 11 in 9..14 "Hinge barrel diameter"
  // why: halfway between the two pad tops, so the rear pad lands flat on the front one when it is folded over.
  let hinge_z = (front_top + rear_top) / 2 + 0.5
  let rear_end = rear_start + rear_len
  let pad_start = hinge_x + 8
  sketch gauge_plan on xy { outline = rect(10, 10) }
  gauge = extrude(gauge_plan, 1)
}''')
# pads
for nm,title,x0,x1,seam,top,pts in [
 ('front','Front pad','s.front_mid - s.front_len / 2','s.front_mid + s.front_len / 2','s.front_seam','s.front_top','[[-84, 12], [-84, -20], [-35.5, 16], [-35.5, -22], [31.5, 16], [31.5, -22], [81, 12], [81, -20]]'),
 ('rear','Rear pad','s.pad_start','s.rear_end - 1.4','s.rear_seam','s.rear_top','[[144, 26], [144, -26], [202, 30], [202, -30], [276, 26], [276, -26]]')]:
    head=f'''  use s = part("sizes.part")
  let x0 = {x0}
  let x1 = {x1}
  let mid = (x0 + x1) / 2
  let len = x1 - x0
  let seam = {seam}
  let top_z = {top}
'''
    W(nm+'_core',f'''
part "{title} core" {{
  material "ASA" (density: 0.00107 g/mm3)
  color "#b9a27c"
  made by print(walls: 4, infill: 25)
  or made by print(process: "SLS"), material "PA12"
{head}  let inset = s.leather + s.foam_side
  let core_top = top_z - s.leather - s.foam

  // The board that the foam is glued to and the leather is pulled around
  sketch board_plan on xy(seam) {{ outline = rect(len - 2 * inset, s.pad_w - 2 * inset, center: [mid, 0], corner: s.edge_r - 2) }}
  board = extrude(board_plan, core_top - seam)
  soft_edge = fillet(edges(board.top, board.sides), 3.5)
  frame print_bed = place(board.top, at: [0, 0])
  // A step all round the underside hides the leather's glued edge, so the pad still sits flat
  sketch step_plan on xy(seam + s.leather + 0.1) {{ outline = rect(len, s.pad_w, center: [mid, 0]) - rect(len - 2 * inset - 26, s.pad_w - 2 * inset - 26, center: [mid, 0], corner: 5) - repeat(circle(d: 12), at: {pts}) }}
  leather_step = cut(step_plan, depth: s.leather + 0.1)
  // Brass M4 inserts, melted in from below
  inserts = hole(board.bottom, at: {pts.replace('[[','[[') if False else '['+', '.join('[%s, %s]'%(a,str(-float(b)).rstrip('0').rstrip('.')) for a,b in __import__('re').findall(r'\[(-?[\d.]+), (-?[\d.]+)\]',pts))+']'}, d: 5.6, depth: 5.2)
}}''')
    W(nm+'_foam',f'''
part "{title} foam" {{
  material "EVA foam" (density: 0.00009 g/mm3)
  color "#d8c98f"
  made by cut then glue
{head}  let inset = s.leather
  let core_in = s.leather + s.foam_side
  sketch outer_plan on xy(seam + s.leather + 0.1) {{ outline = rect(len - 2 * inset, s.pad_w - 2 * inset, center: [mid, 0], corner: s.edge_r - s.leather) }}
  pad = extrude(outer_plan, top_z - s.leather - seam - s.leather - 0.4)
  soft_edge = fillet(edges(pad.top, pad.sides), s.edge_r - s.leather - 0.3)
  // Room for the core that it is glued over
  sketch core_plan on xy(top_z - s.leather - s.foam) {{ outline = rect(len - 2 * core_in, s.pad_w - 2 * core_in, center: [mid, 0], corner: s.edge_r - 2) }}
  core_room = cut(core_plan, depth: top_z - s.leather - s.foam - seam)
}}''')
    W(nm+'_leather',f'''
part "{title} leather" {{
  material "Leather" (density: 0.0009 g/mm3)
  color "#26272a"
  made by cut then sew
{head}  // rough: shown as wrapped and trimmed. Grain, color and stitching are to match the seats.
  sketch outer_plan on xy(seam) {{ outline = rect(len, s.pad_w, center: [mid, 0], corner: s.edge_r) }}
  cover = extrude(outer_plan, top_z - seam)
  soft_edge = fillet(edges(cover.top, cover.sides), s.edge_r - 0.3)
  inside = shell(open: cover.bottom, wall: s.leather)
  // The part that is pulled under the core and glued
  let core_in = s.leather + s.foam_side
  sketch under_plan on xy(seam) {{ outline = rect(len - 1, s.pad_w - 1, center: [mid, 0], corner: s.edge_r - 0.5) - rect(len - 2 * core_in - 25, s.pad_w - 2 * core_in - 25, center: [mid, 0], corner: 5) - repeat(circle(d: 13), at: {pts}) }}
  pulled_under = extrude(under_plan, s.leather)
  // A sewn seam along each side, like the seat bolsters
  let seam_y = s.pad_w / 2 - 15
  sketch crease_plan on xy(top_z) {{ creases = repeat(slot(from: [x0 + 9, 0], to: [x1 - 9, 0], width: 0.9), at: [[0, seam_y], [0, -seam_y]]) }}
  creases = cut(crease_plan, depth: 0.5)
  let count = floor((len - 24) / 5)
  sketch stitch_plan on xy(top_z - 0.2) {{
    out_a = repeat(slot(from: [0, 0], to: [2.9, 0], width: 0.8), at: row(from: [x0 + 11, seam_y + 2.6], to: [x1 - 14, seam_y + 2.6], count: count))
    in_a = repeat(slot(from: [0, 0], to: [2.9, 0], width: 0.8), at: row(from: [x0 + 11, seam_y - 2.6], to: [x1 - 14, seam_y - 2.6], count: count))
    out_b = repeat(slot(from: [0, 0], to: [2.9, 0], width: 0.8), at: row(from: [x0 + 11, -seam_y + 2.6], to: [x1 - 14, -seam_y + 2.6], count: count))
    in_b = repeat(slot(from: [0, 0], to: [2.9, 0], width: 0.8), at: row(from: [x0 + 11, -seam_y - 2.6], to: [x1 - 14, -seam_y - 2.6], count: count))
  }}
  stitches = extrude(stitch_plan, 0.55)
  color stitches.end + stitches.sides "#8d8f92"
}}''')
W('rear_carrier','''
part "Rear armrest frame" {
  use s = part("sizes.part")
  material "ASA" (density: 0.00107 g/mm3)
  color "#3f4246"
  made by print(walls: 6, infill: 100)
  or made by print(process: "SLS"), material "PA12"
  param gap: length = 0.15 in 0.1..0.8 "Gap above the cupholder rim"
  param pin_gap: length = 0.6 in 0.3..1 "Extra width of the pin hole"
  let low = s.deck_h + gap
  let x1 = s.rear_end - 0.8
  let hx = s.hinge_x
  let hz = s.hinge_z

  // The plate that carries the pad. Folded over, its underside faces up
  sketch plate_plan on xy(low) { outline = rect(x1 - hx - 8, s.pad_w, center: [(x1 + hx + 8) / 2, 0], corner: 7) }
  plate = extrude(plate_plan, s.rear_seam - low)
  low_edge = fillet(edges(plate.bottom, plate.sides), 1.5)

  // The barrel, and the web that ties it to the plate, between the two hinge ears
  // why: the web's lower front corner is right under the pin, so it swings clear of the housing.
  sketch hinge_plan on xz(-29.4) { outline = circle(d: s.barrel_d, center: [hx, hz]) + polygon([[hx - 5, hz - 2.2], [hx + 0.5, low], [hx + 30, low], [hx + 30, s.rear_seam - 0.4], [hx + 7.4, s.rear_seam], [hx + 5.4, hz]]) }
  hinge = extrude(hinge_plan, 58.8)
  pin_hole = cut(along: [[hx, -60, hz], [hx, 60, hz]], d: s.pin_d + pin_gap)

  frame print_bed = place(plate.bottom, at: [0, 0])
  root_a = fillet(edges(near: [hx + 8, 29.4, s.rear_seam - 3]), 3)
  root_b = fillet(edges(near: [hx + 8, -29.4, s.rear_seam - 3]), 3)
  // Screws up into the pad's core
  pad_holes = hole(plate.bottom, at: [[144, 26], [144, -26], [202, 30], [202, -30], [276, 26], [276, -26]], d: 4.4, counterbore_d: 8, counterbore_depth: 2.6)
  // Magnets that keep it shut
  magnets = hole(plate.bottom, at: [[282, 33], [282, -33]], d: 8.1, depth: 3.1)
  frame hinge_axis = place(origin: [hx, 0, hz], z: [0, -1, 0], x: [1, 0, 0])
}''')
W('housing','''
part "Cupholder housing" {
  use s = part("sizes.part")
  material "ASA" (density: 0.00107 g/mm3)
  color "#3f4246"
  made by print(walls: 6, infill: 100)
  or made by print(process: "SLS"), material "PA12"
  param cup_a: length = 76 in 66..77 "Front cup opening"
  param cup_b: length = 68 in 60..76 "Rear cup opening"
  param cup_depth: length = 64 in 45..80 "Cup depth"
  param wall: length = 4 in 3..6 "Side wall thickness"
  let x0 = s.rear_start
  let x1 = s.rear_end
  // why: far enough back that a tall paper cup, about 90 wide at its rim, clears the hinge and the folded pad.
  let ax = x0 + 56
  let bx = ax + (cup_a + cup_b) / 2 + 4
  let floor_z = s.deck_h - cup_depth
  let ax_seat = ax

  // The box that stands on the console, where the old cupholder stood
  sketch box_plan on xy(-0.5) { outline = rect(x1 - x0, 84, center: [(x0 + x1) / 2, 0], corner: [5, 8, 8, 5]) }
  box = extrude(box_plan, s.deck_h + 0.5, draft: 2.5 deg)
  hollow = shell(open: box.bottom, wall: wall)

  // Two cup sleeves, open at the top and closed below
  sketch sleeve_plan on xy(floor_z - 3) { sleeve_a = circle(d: cup_a + 6, center: [ax, 0]) & rect(200, 78, center: [ax, 0])
    sleeve_b = circle(d: cup_b + 6, center: [bx, 0]) }
  sleeves = extrude(sleeve_plan, cup_depth + 1)
  sketch bore_plan on xy(s.deck_h) { bore_a = circle(d: cup_a, center: [ax, 0])
    bore_b = circle(d: cup_b, center: [bx, 0]) }
  bores = cut(bore_plan, depth: cup_depth)
  rims = fillet(edges(bores.walls, box.top), 1.6)

  // Two ears that hold the hinge pin
  let ear = formula(is: circle(r: 6.2, center: [s.hinge_x, s.hinge_z]) + polygon([[s.hinge_x - 6.2, s.hinge_z], [s.hinge_x - 5.6, s.deck_h - 2], [s.hinge_x + 7.6, s.deck_h - 2], [s.hinge_x + 7.6, s.deck_h + 6], [s.hinge_x + 6.2, s.hinge_z]]))
  sketch ear_a_plan on xz(-40.3) { outline = ear() }
  ear_a = extrude(ear_a_plan, 10.4)
  sketch ear_b_plan on xz(29.9) { outline = ear() }
  ear_b = extrude(ear_b_plan, 10.4)
  // Solid roots under the ears
  sketch root_plan on xy(2) { roots = repeat(rect(18, 9.4, center: [s.hinge_x + 4.4, 0]), at: [[0, 35.1], [0, -35.1]]) }
  roots = extrude(root_plan, s.deck_h - 3)
  // why: the ears print in flat layers, and a sideways yank would peel those apart. A steel M4 x 35 screw up through each one clamps the layers together.
  sketch screw_plan on xy(37) { pilots = repeat(circle(d: 3.4), at: [[s.hinge_x, 35.1], [s.hinge_x, -35.1]]) }
  ear_screws = cut(screw_plan, depth: 36)
  sketch clear_plan on xy(15) { shanks = repeat(circle(d: 4.4), at: [[s.hinge_x, 35.1], [s.hinge_x, -35.1]]) }
  ear_shanks = cut(clear_plan, depth: 14)
  pin_hole = cut(along: [[s.hinge_x, -60, s.hinge_z], [s.hinge_x, 60, s.hinge_z]], d: s.pin_d + 0.05)

  ear_a_edges = fillet(edges(ear_a.end + ear_a.start, ear_a.sides, convex), 1.4)
  ear_b_edges = fillet(edges(ear_b.end + ear_b.start, ear_b.sides, convex), 1.4)

  // rough: two screw posts between the cups. They move to the old cupholder's two screw holes once those are measured.
  let post_x = ax + cup_a / 2 + 2
  sketch post_plan on xy(floor_z - 3) { posts = repeat(circle(d: 14), at: [[post_x, 30], [post_x, -30]]) }
  posts = extrude(post_plan, cup_depth + 1)
  screws = hole(box.top, at: [[post_x, 30], [post_x, -30]], d: 5.4, counterbore_d: 10.5, counterbore_depth: cup_depth - 3)

  frame print_bed = place(sleeves.start.near([ax_seat, 0, floor_z - 3]), at: [0, 0])
  // Solid behind the finger scoops
  sketch back_plan on xy(6) { backs = repeat(rect(46, 9), at: [[258, 35.6], [258, -35.6]]) - circle(d: cup_b + 1, center: [bx, 0]) }
  backs = extrude(back_plan, s.deck_h - 7)
  // Scoops for a fingertip under the pad's edge, on both sides
  sketch scoop_plan on xy(s.deck_h) { scoops = repeat(ellipse(38, 8), at: [[258, 41.4], [258, -41.4]]) }
  scoops = cut(scoop_plan, depth: 10)
  magnets = hole(box.top, at: [[282, 33], [282, -33]], d: 8.1, depth: 3.1)

  frame hinge_axis = place(origin: [s.hinge_x, 0, s.hinge_z], z: [0, -1, 0], x: [1, 0, 0])
}''')
W('pin','''
part "Hinge pin" {
  use s = part("sizes.part")
  material "304 stainless"
  color "#b9bdc2"
  bought
  designation "Steel rod 4 x 80"
  sketch rod_plan on xz(-40) { outline = circle(d: s.pin_d, center: [s.hinge_x, s.hinge_z]) }
  rod = extrude(rod_plan, 80)
  ends = chamfer(edges(rod.start + rod.end), 0.4)
}''')
t=open(L+'/console.part.txt').read().replace('part("lid.part")','part("front_base.part")')
t=t.replace('  rim = extrude(rim_plan, 2.6, down: true)','  rim = extrude(rim_plan, 2.6, down: true)').rstrip()
assert t.endswith('}')
t=t[:-1]+'''  // rough: where the old cupholder stood. Its deck and well have not been measured.
  sketch deck_plan on xy(rim_z) { outline = rect(182, 86, center: [204, 0], corner: 4) - rect(170, 80, center: [203, 0], corner: 6) }
  deck = extrude(deck_plan, 2.6, down: true)
  sketch well_plan on xy(rim_z) { outline = rect(176, 86, center: [203, 0], corner: 6) - rect(170, 80, center: [203, 0], corner: 6) }
  well = extrude(well_plan, 50, down: true)
}
'''
open(P+'/console.part.txt','w').write(t)
open(P+'/main.asm.txt','w').write('''partdown 2
assembly "Z3 armrest with cupholder" {
  use console = part("console.part")
  use rod = part("rod.part")
  use base = part("front_base.part")
  use rings = part("ring.part", copies: 2)
  use front_core = part("front_core.part")
  use front_foam = part("front_foam.part")
  use front_leather = part("front_leather.part")
  use housing = part("housing.part")
  use pin = part("pin.part")
  use frame_r = part("rear_carrier.part")
  use rear_core = part("rear_core.part")
  use rear_foam = part("rear_foam.part")
  use rear_leather = part("rear_leather.part")
  frame origin = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  joint rod_held = fixed(console.rod_seat, rod.axis_mid, same_way: true)
  joint storage = revolute(rod.axis_mid, base.hinge, limit: 0..72 deg, at: 0 deg, same_way: true)
  joint front_ring = fixed(base.front_peg, rings[0].seat, same_way: true)
  joint rear_ring = fixed(base.rear_peg, rings[1].seat, same_way: true)
  joint core_on = fixed(base.zero, front_core.zero, same_way: true)
  joint foam_on = fixed(front_core.zero, front_foam.zero, same_way: true)
  joint leather_on = fixed(front_core.zero, front_leather.zero, same_way: true)
  joint housing_on = fixed(console.zero, housing.zero, same_way: true)
  joint pin_in = fixed(housing.zero, pin.zero, same_way: true)
  joint cupholder = revolute(housing.hinge_axis, frame_r.hinge_axis, limit: 0..180 deg, at: 0 deg, same_way: true)
  joint rear_core_on = fixed(frame_r.zero, rear_core.zero, same_way: true)
  joint rear_foam_on = fixed(rear_core.zero, rear_foam.zero, same_way: true)
  joint rear_leather_on = fixed(rear_core.zero, rear_leather.zero, same_way: true)
  pose cups_open = [cupholder: 180 deg]
  pose storage_open = [storage: 72 deg]
}
''')
import glob
for f in glob.glob(P+'/*.part.txt'):
    if f.endswith('sizes.part.txt') : continue
    t=open(f).read().rstrip()
    if 'frame zero' not in t: t=t[:-1]+'  frame zero = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n}\n'
    open(f,'w').write(t)
