import json,hashlib,os,sys
d=json.load(open(sys.argv[1])); t=[x['text'] for x in d if x['text'].startswith('{"note"')][0]; F=json.loads(t)['files']; own={f['path']:f for f in F if not f.get('of_type')}
R='project/dash3d/'; loc={os.path.relpath(os.path.join(a,f),R) for a,_,b in os.walk(R+'project') for f in b}
print(len(own),'live own',len(loc),'local')
for p,f in own.items():
    if p not in loc: print('only live',p,f.get('size'))
    elif hashlib.sha256(open(R+p,'rb').read()).hexdigest()!=f.get('sha256'): print('differs',p,f.get('size'),os.path.getsize(R+p))
print('only local',sorted(p for p in loc if p not in own)[:20])
typ=[f for f in F if f.get('of_type')]; 
for f in typ:
    if os.path.exists(R+f['path']) and hashlib.sha256(open(R+f['path'],'rb').read()).hexdigest()!=f.get('sha256'): print('type file changed',f['path'])
