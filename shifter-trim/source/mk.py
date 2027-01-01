import re
R='private/project/'
S='switch-trim/source/project/'
n=open(S+'trim.part.txt').read()
n=n.replace('part "Console trim, original"','part "Shifter and window switch trim"')
n=n.replace('  made by injection_mold\n  or made by print(walls: 4, infill: 40), material "ASA"','  made by print(walls: 6, infill: 100, layer: 0.2 mm), material "ASA"\n  or made by injection_mold')
n=n.replace('  material "ABS"\n','  material "ASA"\n').replace('layer: 0.2 mm), material "ASA"\n','layer: 0.2 mm)\n').replace('or made by injection_mold','or made by injection_mold, material "ABS"')
# whole rear wall again
i=n.index("  // This car's passenger side");j=n.index('  // Side rails:')
n=n[:i]+'@@'+n[j:]
# ledges: 2.1 thick, top face at 11.0
n=n.replace('right_lips = extrude(right_lip_plan, 1.6 mm)','right_lips = extrude(right_lip_plan, ledge_t)').replace('left_lips = extrude(left_lip_plan, 1.6 mm)','left_lips = extrude(left_lip_plan, ledge_t)')
n=n.replace('''  param lip = 1.6 mm in 0.5..3 mm "Factory ledge depth"\n''','''  param lip = 1.6 mm in 0.5..3 mm "Factory ledge depth"\n  param ledge_t = 2.1 mm in 1.2..2.5 mm "Ledge thickness"\n''')
def pts(p,s):
    p=p if s>0 else p[::-1]
    f=lambda a,sg=1:(a if isinstance(a,str) else f'{a} mm')
    return 'polygon(['+', '.join(f'[{x if isinstance(x,str) else f"{round(s*x,3)} mm"}, {f(y)}]' for x,y in p)+'])'
o='''  // Stronger switch mounts, in place of the thin factory sleeves. Each one is a deep box, open toward the door, grown out of the trim.
  // why: the factory holds a switch up by two ledges about 1.6 mm deep on 2 to 3 mm walls, and those tear out. Here the switch's base also stands on a thick floor, so a push goes into the floor and walls.
  param wall_in = 6.5 mm in 4..8 mm "Mount wall, shifter side"
  param wall_front = 6.6 mm in 4..6.8 mm "Mount wall, toward the dash"
  param wall_rear = 8 mm in 4..10 mm "Mount wall, rear"
  param floor_t = 8 mm in 6..12 mm "Floor under the switch"
  param play = 0.4 mm in 0.2..1 mm "Gap between the switch's base and the floor"
  let seat_z = -s.sw_floor - 0.1 mm - play
  let low = seat_z - floor_t
  let ow = s.open_w / 2
  let ol = s.open_l / 2
'''
for nm,s in(('right',1),('left',-1)):
    fr=f'place(origin: [{"" if s>0 else "-"}s.sw_x, s.sw_y, %s], z: [0, 0, 1], x: [cos(s.sw_turn), {"-" if s>0 else ""}sin(s.sw_turn), 0])'
    neg='-' if s>0 else ''; pos='' if s>0 else '-'
    blk=pts([(f'{neg}(ow + wall_in)','-ol - wall_rear'),(12.4,'-ol - wall_rear'),(12.4,'-ol'),(9.8,'-ol'),(9.8,15),(8.4,15),(8.4,'ol + wall_front'),(f'{neg}(ow + wall_in)','ol + wall_front')],s)
    hole=pts([(f'{neg}ow','-ol'),(20,'-ol'),(20,'ol'),(f'{neg}ow','ol')],s)
    rear=pts([(f'{neg}(ow + 1 mm)','-ol - 1 mm'),(9.8,'-ol - 1 mm'),(9.8,-12),(-5.5,-12),(f'{neg}ow',-7),(f'{neg}(ow + 1 mm)',-7)],s)
    shelf=pts([(f'{neg}(ow + 1 mm)',7),(f'{neg}ow',7),(-8.6,8.9),(9.3,9.2),(13,9.2),(13,16.5),(8.4,'ol'),(8.4,'ol + 1 mm'),(f'{neg}(ow + 1 mm)','ol + 1 mm')],s)
    outer=pts([(4,'-ol - wall_rear'),(11.5,'-ol - wall_rear'),(13,'-ol - wall_rear + 1.5 mm'),(13,10),(8.7,10),(9.3,8.9),(9.3,-9.5),(6.7,-12.5),(4,-12.5)],s)
    o+=f'''  frame {nm}_low = {fr%'low'}
  frame {nm}_ledge = {fr%'-s.sleeve_z'}
  sketch {nm}_mount_plan on {nm}_low {{
    block = {blk}
    room = {hole}
    walls = block - room
  }}
  {nm}_mount = extrude({nm}_mount_plan, -low - t + 0.2 mm)
  // Floor: a bar under each end of the switch's base, joined along the door side. The plug passes between them.
  sketch {nm}_floor_plan on {nm}_low {{
    rear = {rear}
    shelf = {shelf}
    outer = {outer}
    floor = rear + shelf + outer
  }}
  {nm}_floor = extrude({nm}_floor_plan, floor_t)
  // Room below each ledge for the switch's spring clips.
  sketch {nm}_clip_plan on {nm}_ledge {{ rooms = repeat(rect(7.6 mm, 4.2 mm), at: [[0, ol + 0.3 mm], [0, -ol - 0.3 mm]]) }}
  {nm}_clip_rooms = cut({nm}_clip_plan, depth: 7 mm)

'''
n=n.replace('@@',o)
n=n.replace('  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1])\n}','  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1])\n}')
open(R+'trim.part.txt','w').write(n)
a=open(S+'main.asm.txt').read()
a='\n'.join(l for l in a.split('\n') if 'brace' not in l and 'tool' not in l).replace('M Coupe window','M Coupe shifter')
a=a.replace('partdown 3\n','partdown 3\nassembly "M Coupe shifter and window switch trim" {\n',1)
open(R+'main.asm.txt','w').write(a)
