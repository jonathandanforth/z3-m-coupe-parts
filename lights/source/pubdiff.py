import json,hashlib,os,sys
raw=json.load(open(sys.argv[1])); t=[x['text'] for x in raw if x['text'].startswith('{')][0]; F=[f for f in json.loads(t)['files'] if not f.get('of_type')]
live={f['path']:f for f in F}; pre=set(p.split('/')[0] for p in live); print(len(live),pre)
h=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
def loc(d): return {'project/'+f:(h(f'{d}/{f}'),os.path.getsize(f'{d}/{f}')) for f in os.listdir(d)}
p4,p5=loc('project/p4'),loc('project/p5')
print('LIVE differs from p4:',[ (p,f['size']) for p,f in live.items() if p4.get(p,(0,))[0]!=f.get('sha256')]); print('p4 not live',[p for p in p4 if p not in live])
ch=[p for p,v in p5.items() if live.get(p,{}).get('sha256')!=v[0]]; rm=[p for p in live if p.startswith('project/') and p not in p5]
print('change',len(ch),sum(p5[p][1] for p in ch)/1e6,'MB; remove',rm)
B=[[]];s=0
for p in sorted(ch,key=lambda p:-p5[p][1]):
    if s+p5[p][1]>60e6: B.append([]);s=0
    B[-1].append(p); s+=p5[p][1]
json.dump({'b':B,'rm':rm},open('work/w/pub.json','w')); print([len(b) for b in B])
