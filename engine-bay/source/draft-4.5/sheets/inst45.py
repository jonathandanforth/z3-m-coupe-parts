import shutil,os,json,trimesh
N='work/n45/';D='project/w/d3/'
A=open('project/w/s2/names_45.txt').read().split();K=json.load(open(D+'pieces.json'));no=[]
for n in A:
    shutil.copy(N+n+'.stl',D+'stl/'+n+'.stl');shutil.copy(N+'light/'+n+'.stl',D+'light/'+n+'.stl')
    if os.path.exists(N+'step/'+n+'.step'):shutil.copy(N+'step/'+n+'.step',D+'step/'+n+'.step')
    else:no.append(n)
    m=trimesh.load(N+n+'.stl');K[n]=m.body_count
    if not m.is_watertight or len(m.faces)>=20000:print('!!',n,m.is_watertight,len(m.faces))
json.dump(K,open(D+'pieces.json','w'))
for k,e in(('stl','stl'),('light','stl'),('step','step')):
    
    for g in('water-outlet','condenser-arm'):
        f=D+k+'/'+g+'.'+e
        if os.path.exists(f):os.remove(f)
print('no step yet',no)
