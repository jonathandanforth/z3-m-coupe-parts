import json,glob,os,sys
f=sys.argv[1];d=json.load(open(f));L={}
for t in d:
    s=t['text'];
    i=s.find('{')
    if i<0:continue
    try:j=json.loads(s[i:])
    except Exception:
        j=json.JSONDecoder().raw_decode(s[i:])[0]
    for x in j.get('files',[]):
        p=x['path'];
        import re;p=re.sub(r'<[^>]*>','',p);L[p]=(x.get('sha256'),x.get('of_type'),x.get('size'))
live=json.load(open('work/live.json'))
own={p:v[0] for p,v in L.items() if not v[1]}
print(len(L),len(own),'live.json',len(live))
print('changed',[p for p in own if p in live and live[p]!=own[p]][:20]);print('new',[p for p in own if p not in live][:20]);print('gone',[p for p in live if p not in own][:20])
json.dump(own,open('work/live_now.json','w'))
