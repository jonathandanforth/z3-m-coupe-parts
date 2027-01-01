import sys
# One source for all four braces: python3 gen/make.py OUTDIR
n=open('gen/base.part.txt').read()
k=n.index('  sketch notch_plan');e=n.index('\n',n.index('  notch = cut'))+1
walls='''  // Walls to build in where the factory wall has torn away. Each has a ledge for the switch's tab, and the spring clip grips it from below.
  // Turn on the rear_ or front_ features that fit the car. Leave them off for a wall that is whole.
  param face = 19.2 mm in 18.8..20.2 mm "Built-in wall, from the switch's middle"
  param ledge = 1.25 mm in 0.8..2 mm "Ledge depth of a built-in wall"
  param ledge_top = 11.5 mm in 10.5..12.5 mm "Top of a built-in ledge, below the trim's top"
  param ledge_t = 1.2 mm in 1..2 mm "Ledge thickness"
  let under = -ledge_top - ledge_t
  let start = -5.8 mm
  let thin = rear - 1.05 mm
  // A thin web ties the rear wall to the inner wall behind the stubs of the factory wall. The end slopes, so it prints without support.
  sketch rear_plan on xy(rim) { b = polygon([[-sx - 1 mm, -rear], [-sx - 1 mm, -thin], [start - (thin - face), -thin], [start, -face], [6.5 mm, -face], [6.5 mm, -rear]]) }
  {R}rear_block = extrude(rear_plan, top - rim)
  sketch rear_ledge_plan on xy(under) { b = polygon([[start - 0.8 mm, -face - 0.8 mm], [start + ledge, -face + ledge], [5.8 mm, -face + ledge], [5.8 mm, -face - 0.8 mm]]) }
  {R}rear_ledge = extrude(rear_ledge_plan, ledge_t)
  // The front wall is low and slopes on one side, because there is no room for a web between the sleeve and the frame's ledge.
  sketch front_plan on xz(-front) { b = polygon([[-9.6 mm, rim - 1 mm], [6.5 mm, rim - 1 mm], [6.5 mm, -7.5 mm], [-1.8 mm, -7.5 mm], [-9.6 mm + 0.5 mm, rim]]) }
  {F}front_block = extrude(front_plan, front - face)
  sketch front_ledge_plan on xz(-face - 0.8 mm) { b = polygon([[-7.5 mm, under], [5.8 mm, under], [5.8 mm, -ledge_top], [-6.3 mm, -ledge_top]]) }
  {F}front_ledge = extrude(front_ledge_plan, ledge + 0.8 mm)

  // Room for the switch's spring clips.
  sketch notch_plan on xy({nz}) { b = polygon([[-3.6 mm, 1 mm - in_y], [{nx} mm, 1 mm - in_y], [3.6 mm, -in_y - 2.6 mm], [-3.6 mm, -in_y - 2.6 mm]]) }
  notch = cut(notch_plan, depth: {nd})
  sketch front_notch_plan on xy({fz}) { b = polygon([[-3.6 mm, in_y - 1 mm], [6 mm, in_y - 1 mm], [4.4 mm, in_y + 1.75 mm], [-3.6 mm, in_y + 1.75 mm]]) }
  front_notch = cut(front_notch_plan, depth: {fd})
'''
n=n[:k]+walls+n[e:]
V={'brace':('Switch brace','For a hole with both factory walls whole. It also holds a switch where they are torn, but then nothing grips the spring clip there.','//off ','//off '),
   'brace_torn':('Switch brace, new rear wall',"For a hole whose rear factory wall has torn away, as on this car's passenger side. A raised block takes that wall's place.",'','//off '),
   'brace_front':('Switch brace, new front wall',"For a hole whose front factory wall has torn away. A raised block takes that wall's place.",'//off ',''),
   'brace_both':('Switch brace, new front and rear walls',"For a hole whose front and rear factory walls have both torn away. Raised blocks take their place.",'','')}
for f,(t,w,R,F) in V.items():
    x=n.replace('part "Switch brace"',f'part "{t}"').replace('{what}',w).replace('{R}',R).replace('{F}',F)
    on=not R;fo=not F
    x=x.replace('{nz}','under' if on else 'rim').replace('{nx}','6.6').replace('{nd}','9.8 mm' if on else '7 mm').replace('{fz}','under' if fo else 'rim').replace('{fd}','9.8 mm' if fo else '7 mm')
    open(f'{sys.argv[1]}/{f}.part.txt','w').write(x)
