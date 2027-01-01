import csv,json,shutil,os,math
R=os.path.expanduser('~/b/project/'); P=list(csv.DictReader(open('underbody/parts.csv')))
MM={'steel and rubber':'1018 steel','plastic with rubber bushings':'ABS','cast aluminum and rubber':'A356','forged steel':'4140','urethane foam':'Rubber','composite':'ABS','composite with metal thread':'ABS','embossed aluminum foil':'5052-H32','anodized aluminum':'6061-T6','aluminum with rubber pad':'6061-T6','rubber and steel':'Rubber','cast aluminum':'A356','forged aluminum':'6061-T6','aluminum sheet':'5052-H32','cast aluminum and rubber':'A356','rubber':'Rubber','plastic':'ABS','cast iron':'Cast iron','stainless steel':'304 stainless','spring steel':'Spring steel'}
rho={'A356':2680,'5052-H32':2680,'Rubber':1200,'Cast iron':7200,'Spring steel':7850}
def f3(v): return '['+', '.join(f'{a:g} mm' if a else '0' for a in v)+']'
PIV={}
for p in P:
    n=p['name']; e='_front' if '_front' in n else '_rear'
    if n.startswith(('wheel_front','wheel_rear','wheel_cap','wheel_badge','valve_','tyre_','brake_disc','hub_','wheel_bolt')): PIV[n]=((698.83,0,316.77),(1,0,.0384158)) if e=='_front' else ((746,2459,314),(1,0,0)); PIV[n]=PIV[n] if not n.endswith('_right') else ((-PIV[n][0][0],)+PIV[n][0][1:],(-1,0,0))
for n in('halfshaft_rear','halfshaft_boot_inner','halfshaft_boot_outer'): PIV[n]=((177,2455,318),(1,0.00875,-0.00875))
for n in('halfshaft_joint_inner','halfshaft_bolts','differential_output_flange'): PIV[n]=((146,2455,318),(1,0,0))
for n in('halfshaft_joint_outer','halfshaft_joint_core'): PIV[n]=((746,2459,314),(1,0,0))
DRV=('gearbox_output_flange','flex_disc','flex_disc_bolts','driveshaft_slide_nut','driveshaft_spline','driveshaft_joint_crosses','driveshaft_rear','driveshaft_rear_flange','driveshaft_flange_bolts','differential_input_flange')
for n in('driveshaft_front',)+DRV: PIV[n]=((-3,858,322),(0,1,0))
u=[];fr=[];j=[]
import grp_ as grp
for p,SF in grp.rows(P):
    n=p['name']
    if n.endswith('_right') and n[:-6] in PIV: continue
    m=p['material']; mat=MM.get(m,'1018 steel'); d=f' (density: {rho[mat]} kg/m3)' if mat in rho else ''
    how={'rubber':'mold','plastic':'injection_mold','rubber and steel':'mold','steel and rubber':'mold','urethane foam':'mold','plastic with rubber bushings':'injection_mold','composite':'injection_mold','zinc plated steel':'forge then machine'}.get(m) or ('cast' if m.startswith('cast') else 'forge then machine' if 'forged' in m else 'form' if m=='spring steel' else 'bend then weld' if 'tube' in m or 'stainless' in m else 'stamp then weld' if 'sheet' in m else 'forge then machine' if any(k in n for k in('shaft','tie','link','hub')) else 'stamp then weld')
    w='// rough: shape simplified, sizes estimated from photos\n  ' if p['detail']=='approximate' else ''
    piv=PIV.get(n); s=f'partdown 3\npart "{p["title"].removesuffix(" left") if n+"_right" in PIV else p["title"]}" {{\n  material "{mat}"{d}\n  color "{p["color"]}"\n  made by {how}\n  {w}body = import("{n}.step")\n'
    o,z=piv or ((0,0,0),(0,0,1)); x=(0,1,0) if z==(0,0,1) else (0,0,1)
    if abs(z[2])<.1 and z[2]: x=(-z[2],0,1)
    v=lambda t:'['+', '.join(f'{a:g}' for a in t)+']'
    s+=f'  frame car = place(origin: {f3(o)}, z: {v(z)}, x: {v(x)})\n}}\n'; open(R+n+'.part.txt','w').write(s); shutil.copyfile(SF,R+n+'.step.txt')
    turned=n+'_right' in PIV
    for side in((1,-1) if 'mirr' in p['side'] or turned else (0,)):
        k=n+{1:'_l',-1:'_r',0:''}[side]
        u.append(f'  use {k} = part("{n}.part"{", mirror: yz" if side<0 and not turned else ""})')
        g=side or 1; mir=lambda t:(t[0]*g,)+tuple(t[1:])
        if not piv: j.append(f'  joint at_{k} = fixed(car, {k}.car, same_way: true)'); continue
        fr.append(f'  frame pivot_{k} = place(origin: {f3(mir(o))}, z: {v(mir(z))}, x: {v(mir(x))})')
        if n=='driveshaft_front': j.append((0,f'  // Turning the driveshaft turns the rear wheels through the final drive\n  joint driveshaft = revolute(pivot_{k}, {k}.car, same_way: true)'))
        elif n in DRV: j.append((2,f'  joint turn_{k} = revolute(pivot_{k}, {k}.car, same_way: true, follows: driveshaft)'))
        elif n=='tyre_front': j.append((0,f'  joint front_wheel_{k[-1]} = revolute(pivot_{k}, {k}.car, same_way: true)'))
        elif 'front' in n: j.append((2,f'  joint turn_{k} = revolute(pivot_{k}, {k}.car, same_way: true, follows: front_wheel_{k[-1]})'))
        else: j.append((2,f'  joint turn_{k} = revolute(pivot_{k}, {k}.car, same_way: true, follows: driveshaft, ratio: {"-" if k.endswith("_r") else ""}1 / final_drive)'))
J=[a for a in j if isinstance(a,str)]+[a[1] for a in sorted([a for a in j if not isinstance(a,str)],key=lambda a:a[0])]
open(R+'main.asm.txt','w').write('partdown 3\nassembly "M Coupe underbody" {\n  param final_drive: ratio = FD in 2.5..4.5 "Final drive ratio (42 to 13 teeth, BMW parts list)"\n'.replace('FD','3.23')+'\n'.join(u+['  frame car = place(origin: [0, 0, 0], z: [0, 0, 1], x: [0, 1, 0])']+fr+J)+'\n}\n')
json.dump({"v":1,"createdOnFiles":{"v":1,"at":"2026-12-27T03:20:00Z"},"title":"M Coupe underbody and wheels","up":"z","units":"engineering","couldInjure":True,"risks":[],"suggest":[{"title":"Try it","about":"Turn the driveshaft and rear wheels"},{"title":"Build it","about":"Print a scale model of the underside"},{"title":"Show exhaust","about":"Follow the gas from engine to tips"},{"title":"Compare clearance","about":"See the lowest points under the car"}]},open(R+'design.json','w'))
