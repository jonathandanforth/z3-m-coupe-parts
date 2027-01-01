# the seven parts under the dash now belong to the dashboard thread (draft 7): copy theirs over ours. Run after any wraps.py export.
import json,shutil,csv,trimesh
D='dashboard/'; O='work/w/out/'; N=['glove_box','glove_box_handle','glove_box_lock','dash_lower_end','dash_lower_end_button','dash_lower_end_outer','dash_lower_closing']
C=[r for r in csv.reader(open(D+'parts.csv'))]; T={r[0]:r for r in C}; J=json.load(open(O+'wraps.json'))
for n in N:
    for e in('stl','step'): shutil.copyfile(f'{D}{e}/{n}.{e}',f'{O}{n}.{e}')
    m=trimesh.load(O+n+'.stl'); q=next(x for x in J if x['name']==n); t=T[n]; q.update(title=t[1],color=t[4],material=t[5],level=t[6],source=t[7]+'; from the dashboard model, draft 7',faces=len(m.faces),min=m.bounds[0].round(1).tolist(),max=m.bounds[1].round(1).tolist()); print(n,m.is_watertight,len(m.faces),q['min'],q['max'])
json.dump(J,open(O+'wraps.json','w'),indent=1)

# the console's switches too: they sit in the shifter surround's holes
J=json.load(open(O+'trim.json')); b=next(x for x in J if x['name']=='switch_row')
for n in('switch_row','switch_symbols'):
    shutil.copyfile(f'{D}stl/{n}.stl',f'{O}{n}.stl'); shutil.copyfile(f'{D}step/dash_{n}.step',f'{O}{n}.step'); m=trimesh.load(O+n+'.stl'); t=T['dash_'+n]; q=next((x for x in J if x['name']==n),None)
    if q is None: q=dict(b); J.append(q)
    q.update(name=n,title=t[1],color=t[4],material=t[5],level=t[6],source=t[7]+'; from the dashboard model, draft 7',faces=len(m.faces),bodies=int(m.body_count),min=m.bounds[0].round(1).tolist(),max=m.bounds[1].round(1).tolist())
json.dump(J,open(O+'trim.json','w'),indent=1)
