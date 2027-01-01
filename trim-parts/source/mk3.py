import json,subprocess,os,sys
S=open('S').read().strip(); os.makedirs('deliver/print',exist_ok=True); os.makedirs('spec',exist_ok=True)
sup={"enable_support":"1","support_type":"tree(auto)","support_on_build_plate_only":"0"}
J={ # file: (title, plates[(name,[stl..])], needs support)
'cabin-air-outlet-asa':('Cabin air outlet',[('Outlet, print two',['cabin-air-outlet'])],1),
'door-speaker-covers-asa':('Door speaker covers',[('Left and right',['door-speaker-cover-left','door-speaker-cover-right'])],0),
'front-bumper-side-supports-asa':('Front bumper side supports',[('Both sides',['front-bumper-side-support-a','front-bumper-side-support-b'])],0),
'front-plate-base-asa':('Front plate base',[('Pieces 1 to 3',['front-plate-base-1-of-3','front-plate-base-2-of-3','front-plate-base-3-of-3'])],0),
'inner-sill-strips-asa':('Inner sill strips',[('Side A',[f'inner-sill-strip-a-{i}-of-3' for i in(1,2,3)]),('Side B',[f'inner-sill-strip-b-{i}-of-3' for i in(1,2,3)])],1),
'steering-column-cover-lower-asa':('Steering column cover, lower',[('Cover',['steering-column-cover-lower'])],1),
'tool-tray-asa':('Tool tray',[(n,[n]) for n in ['tool-tray-deck-1a','tool-tray-deck-1b','tool-tray-deck-2a','tool-tray-deck-2b','tool-tray-side-1','tool-tray-side-2','tool-tray-side-3','tool-tray-well-1','tool-tray-well-2']],1)}
import trimesh
for f,(t,pl,s) in J.items():
    if len(sys.argv)>1 and f not in sys.argv[1:]: continue
    P=[]
    for n,st in pl:
        ex=[trimesh.load(f'print/{x}.stl').extents for x in st]; gap=6; hor=sum(e[1] for e in ex)+gap*(len(ex)-1); ver=hor>sum(e[0] for e in ex)+gap*(len(ex)-1)
        ax=0 if ver else 1; tot=sum(e[ax] for e in ex)+gap*(len(ex)-1); c=128-tot/2; ob=[]
        for x,e in zip(st,ex):
            q=[128,128]; q[ax]=c+e[ax]/2; c+=e[ax]+gap; ob.append(dict(name=x,position=q,parts=[dict(stl=os.path.abspath(f'print/{x}.stl'),filament=1,name=x)]))
        print(f,n,round(tot),max(e[1-ax] for e in ex).round())
        P.append(dict(name=n,objects=ob))
    ov={"wall_loops":"3","sparse_infill_density":"20%","brim_type":"auto_brim"}; ov.update(sup if s else {})
    sp=dict(profiles=os.path.expanduser('~/bambustudio/resources/profiles/BBL'),printer='Bambu Lab P1S 0.4 nozzle',process='0.20mm Standard @BBL X1C',bed='Textured PEI Plate',ams=[4,4],filaments=[dict(profile='Bambu ASA @BBL X1C',color='#1E1E1E',name='ASA black')],process_overrides=ov,title=t+', draft 1',plates=P)
    json.dump(sp,open(f'spec/{f}.json','w'))
    for c in (['make_3mf.py',f'spec/{f}.json',f'deliver/print/{f}.3mf'],['verify_3mf.py',f'deliver/print/{f}.3mf']):
        r=subprocess.run([sys.executable,S+'/'+c[0]]+c[1:],capture_output=True,text=True);print('  ',c[0],r.returncode,(r.stdout+r.stderr).strip().splitlines()[-3:])
