import json,subprocess,os,sys,trimesh
S=open('S').read().strip(); P=[]
for side in('left','right'):
    for k,f in(('body',1),('backing',2),('chrome',3)):
        st=[f'side-gill-{k}-{side}-{i}' for i in(1,2)]; e=[trimesh.load(f'gout/{x}.stl').extents for x in st]; t=e[0][1]+e[1][1]+8; y=128-t/2; ob=[]
        for x,q in zip(st,e): ob.append(dict(name=x,position=[128,y+q[1]/2],parts=[dict(stl=os.path.abspath(f'gout/{x}.stl'),filament=f,name=x)])); y+=q[1]+8
        P.append(dict(name=f'{side.capitalize()} {k}',objects=ob))
F=[dict(profile='Bambu ASA @BBL X1C',color=c,name=n) for c,n in(('#F2B90D','ASA yellow, paint over'),('#1E1E1E','ASA black'),('#B9BDC2','ASA gray, chrome over'))]
sp=dict(profiles=os.path.expanduser('~/bambustudio/resources/profiles/BBL'),printer='Bambu Lab P1S 0.4 nozzle',process='0.20mm Standard @BBL X1C',bed='Textured PEI Plate',ams=[4,4],filaments=F,process_overrides={"wall_loops":"3","sparse_infill_density":"20%","brim_type":"auto_brim","enable_support":"1","support_type":"tree(auto)","support_on_build_plate_only":"0"},title='Side fender grilles, draft 1',plates=P)
json.dump(sp,open('spec/gill.json','w')); o='deliver/print/side-fender-grilles-asa.3mf'
for c in(['make_3mf.py','spec/gill.json',o],['verify_3mf.py',o]): r=subprocess.run([sys.executable,S+'/'+c[0]]+c[1:],capture_output=True,text=True); print(c[0],r.returncode,(r.stdout+r.stderr).strip()[-900:])
