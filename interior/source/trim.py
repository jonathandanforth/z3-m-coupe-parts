"""Takes the shifter and window switch trim parts from their own design (already placed in the car's axes)."""
import json,shutil,trimesh,os
from build123d import import_step,export_step,Pos      # console parts move 26 back and 4 down with the whole console, see export.py
S='switch-trim/car-axes/'; O='work/w/out/'; SRC='phone scans, photos of a new trim, and a listed switch size; from the switch trim design, draft 0.8.1'
P=[('trim','shifter_surround','Shifter and window switch trim','#1a1b1c','ABS'),('ring','shifter_ring','Shifter boot ring with screws','#c9ccd0','chromed metal'),('gasket','shifter_gasket','Shifter boot gasket','#111213','foam'),('boot','shifter_boot','Shifter boot','#242528','leather'),
('window_switch_left','window_switch_left','Window switch, driver side','#17181a','ABS'),('window_switch_right','window_switch_right','Window switch, passenger side','#17181a','ABS'),('buttons','switch_row','Dash button strip and lighter','#202123','ABS')]
P+=[('brace_left','window_switch_brace_left','Window switch brace, driver side (option)','#3b6ea5','ASA'),('brace_right','window_switch_brace_right','Window switch brace, passenger side (option)','#3b6ea5','ASA')]
M=[]
for f,n,t,c,m in P:
    os.makedirs('work/w/raw',exist_ok=True)
    for e in('stl','step'): shutil.copyfile(S+f+'.'+e,'work/w/raw/'+n+'.'+e)
    q=trimesh.load(S+f+'.stl'); q.apply_translation((0,26,-4)); q.export(O+n+'.stl'); export_step(Pos(0,26,-4)*import_step(S+f+'.step'),O+n+'.step'); M.append(dict(name=n,title=t,area='Center console',side='one',color=c,material=m,level='detailed',source=SRC,option='brace' if 'brace' in n else '',faces=len(q.faces),bodies=q.body_count,min=q.bounds[0].round(1).tolist(),max=q.bounds[1].round(1).tolist())); print(n,len(q.faces),q.is_watertight)
from build123d import import_step,export_step; from controls import SHIFT,COVT,IG,c0,c1; import numpy as np
# steering column covers of the trim parts design, drawn from the owner's photo of the loose piece and product photos
for n,t in(('steering_column_cover_lower','Steering column cover, lower'),('steering_column_cover_upper','Steering column cover, upper')):
    for e in('stl','step'): shutil.copyfile('trim-parts/car/trim_'+n+'.'+e,O+n+'.'+e)
    s_=max(      # draft 4.7 has slots, joint and lock hole as in the passenger-seat photo and stands in its place
        import_step(O+n+'.step').solids(),key=lambda q:q.volume); print(n,s_.is_valid,round(s_.volume/1e3,1))
    from surfmesh import fmesh
    q=next((a for a in (fmesh(s_,*p_) for p_ in((.05,.2),(.08,.25),(.12,.3),(.2,.4))) if a.is_watertight and len(a.faces)<19000),None) or fmesh(s_,.2,.4); print(' mesh',q.is_watertight,len(q.faces)); q.export(O+n+'.stl'); export_step(s_,O+n+'.step'); M.append(dict(name=n,title=t,area='Steering and pedals',side='one',color='#1b1c1e',material='ABS',level='detailed',source='the trim parts design, draft 4.7: redrawn over a photo taken on the passenger seat of a yellow M Coupe; place from that photo, about 5 mm; the front end is hidden in the dash',option='',faces=len(q.faces),bodies=q.body_count,min=q.bounds[0].round(1).tolist(),max=q.bounds[1].round(1).tolist()))
json.dump(M,open(O+'trim.json','w'),indent=1)
# the switch meshes have pinholes along shared edges: remesh those from their solids
from build123d import import_step
for r in M:
    q=trimesh.load(O+r['name']+'.stl')
    if q.is_watertight: continue
    for tol,ang,dg in((.05,.2,4),(.05,.3,3),(.1,.4,3),(.1,.4,2),(.2,.6,3)):
        L=[]
        for s in import_step(O+r['name']+'.step').solids():
            v,f=s.tessellate(tol,ang); t=trimesh.Trimesh([tuple(p) for p in v],f); t.merge_vertices(digits_vertex=dg); t.update_faces(t.nondegenerate_faces()); L.append(t)
        if all(t.is_watertight for t in L): m=trimesh.util.concatenate(L); m.export(O+r['name']+'.stl'); r['faces']=len(m.faces); print('remeshed',r['name'],len(m.faces),trimesh.load(O+r['name']+'.stl').is_watertight); break
    else: print('still open',r['name'],[t.is_watertight for t in L])
json.dump(M,open(O+'trim.json','w'),indent=1)
