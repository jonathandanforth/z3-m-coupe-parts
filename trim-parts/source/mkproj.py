import sys,json,re
R=310/337   # draft 2 size
P=sys.argv[1]
parts={ # file:(title,material,color,frames,note)
'cabin_air_outlet':('Cabin air outlet','ASA','#2b2d31',[('flap_up',2.9,58,-25.1),('flap_low',2.9,9.5,-25.1)],'the flap seats and the clip depth were not visible in the photo'),
'outlet_flap':('Cabin air outlet flap','TPU 95A','#17181a',[],'the flap is a plain sheet cut to cover the openings'),
'door_speaker_cover':('Door speaker cover','ASA','#34363b',[],'the back side was not photographed, so depth and clips are guesses'),
'bumper_side_support':('Front bumper side support','ASA','#2b2d31',[],'thickness and the back side are guesses'),
'front_plate_base':('Front plate base','ASA','#2b2d31',[],'how far it stands off the bumper is a guess'),
'inner_sill_strip':('Inner sill strip','ASA','#3b3d42',[],'the clips underneath were not visible and are left out'),
'steering_column_cover':('Steering column cover, lower','ASA','#2b2d31',[],'depth and the screw bosses inside are guesses'),
'side_gill_body':('Side fender grille, painted body','ASA','#e0ab00',[],'x'),
'side_gill_backing':('Side fender grille, black backing','ASA','#1b1c1f',[],'x'),
'side_gill_chrome':('Side fender grille, bright bar and blades','ASA','#b9bdc2',[],'x'),
'tool_tray_deck':('Tool tray, tool deck','ASA','#33353a',[],'pocket depths are guesses'),
'tool_tray_side':('Tool tray, side panel','ASA','#33353a',[],'the height is a guess'),
'tool_tray_well':('Tool tray, jack well','ASA','#33353a',[],'the depth is a guess')}
for f,(t,m,c,fr,n) in parts.items():
    s=f'''partdown 3
part "{t}" {{
  material "{m}"
  color "{c}"
  made by print(walls: 3, infill: 20, supports: true)
  // rough: outline scaled from floor tiles in one photo, about 4 percent either way (draft 2, resized from the door triangle), and {n}. Measure the real part before trusting a print.
  body = import("{f}.step")
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1])
'''
    if 'side_gill' in f: s=re.sub(r'// rough:.*','// rough: outline traced from a photo with a steel ruler in it, about 2 percent either way. All depths are guesses, and the clips on the back are left out.',s).replace('.step")','.stl")')
    for a,x,y,z in fr:
        x,y,z=[round(v*R,3) for v in(x,y,z)]; s+=f'  frame {a} = place(origin: [{x} mm, {y} mm, {z} mm], z: [0, 0, 1])\n'
    open(f'{P}/{f}.part.txt','w').write(s+'}\n')
use=[];jo=[]
def add(n,f,x,y,z,mir=False):
    if 'gill' not in n: x,y,z=[round(v*R,2) for v in(x,y,z)]
    use.append(f'  use {n} = part("{f}.part"'+(', mirror: yz' if mir else '')+')')
    jo.append(f'  frame {n}_place = place(origin: [{x} mm, {y} mm, {z} mm], z: [0, 0, 1])\n  joint {n}_rest = fixed({n}_place, {n}.seat, same_way: true)')
for n,f in(('tray_deck','tool_tray_deck'),('tray_side','tool_tray_side'),('tray_well','tool_tray_well')): add(n,f,-262,10,82)
add('plate_base','front_plate_base',-278,-200,14); add('column_cover','steering_column_cover',-21,-370,0)
for n,f,x,y,z in(('sill_strip','inner_sill_strip',365,-300,3),('speaker_cover','door_speaker_cover',440,300,16),('air_outlet','cabin_air_outlet',445,60,25.1),('side_support','bumper_side_support',445,-100,0)):
    for side in('left','right'):
        add(f'{n}_{side}',f,x if side=='left' else -x,y,z,side=='right')
for side in('left','right'):
    for k in('body','backing','chrome'): add(f'gill_{k}_{side}',f'side_gill_{k}',290 if side=='left' else -290,-700,18.6,side=='right')
    for k in('up','low'):
        use.append(f'  use flap_{k}_{side} = part("outlet_flap.part"'+(', mirror: yz' if side=='right' else '')+')')
        jo.append(f'  joint flap_{k}_{side}_hinge = fixed(air_outlet_{side}.flap_{k}, flap_{k}_{side}.seat, same_way: true)')
open(P+'/main.asm.txt','w').write('partdown 3\nassembly "M Coupe trim parts" {\n  // rough: laid out on a floor to look at, not where they sit in the car. The tray pieces are in their true places to each other.\n'+'\n'.join(use+jo)+'\n}\n')
json.dump({"v":1,"createdOnFiles":{"v":1,"at":"2026-12-27T03:30:00Z"},"title":"M Coupe trim parts","units":"engineering","up":"z","couldInjure":True,"risks":[],"suggest":[{"title":"Build it","about":"Print in ASA, after measuring"},{"title":"Strength test","about":"Check the tray under a jack's weight"}]},open(P+'/design.json','w'))
json.dump({"name":"Bambu Lab P1S","bed":["256 mm","256 mm","256 mm"]},open(P+'/printer.txt','w'))
json.dump({"title":"Try it","about":"Pick up the trim parts and look them over","show":"world","format":"4.160","physics":8,"result":"simulated","scaleProp":False,
"design":{"loose":["column_cover","side_support_left","side_support_right","speaker_cover_left","speaker_cover_right"]},
"props":{"hammer":{"model":"hammer","at":["-240 mm","-480 mm",0],"turn":[0,0,"80 deg"]}},
"grips":{"column_cover":{"kind":"edge","at":["119 mm","55 mm","6 mm"],"from":[1,0,0],"thumb":[0,0,1]}},
"camera":{"from":["-65 deg","42 deg"],"at":[0,"-60 mm","30 mm"],"span":"1700 mm"},
"scenes":[{"title":"Pick up the column cover","duration":"4 s","expect":["travel of column_cover over 60 mm"],
"steps":[{"t":"0.6 s","for":"1.6 s","carry":"column_cover","to":["60 mm","-480 mm","150 mm"],"hold":"1 s","button":"Pick it up"}]}]},open(P+'/try_it.tab.txt','w'),indent=1)
