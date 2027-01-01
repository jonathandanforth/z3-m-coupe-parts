import json,sys,hashlib,os
f=sys.argv[1];d=json.load(open(f));t=max((x['text'] for x in d if x.get('type')=='text'),key=len);i=t.find('{');j=json.JSONDecoder().raw_decode(t[i:])[0]
F=j.get('files') or [];print(j.get('version'),len(F),list(F[0].keys()))
P='project/w/0224a615/';L={}
for q in F:
    p=q['path'];L[p]=q.get('sha256')
json.dump({k:v for k,v in L.items() if v},open('work/live_now.json','w'))
loc={}
for r,_,fs in os.walk(P+'project'):
    for n in fs:
        p=os.path.join(r,n);loc[os.path.relpath(p,P)]=hashlib.sha256(open(p,'rb').read()).hexdigest()
dif=[p for p in loc if p in L and L[p] and L[p]!=loc[p]];print('differ',dif[:20],len(dif));print('live only',[p for p in L if p.startswith('project/') and p not in loc][:20]);print('local only',[p for p in loc if p not in L][:20])
