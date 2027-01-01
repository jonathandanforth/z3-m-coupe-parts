import json,os
p=json.load(open('work/pub.json'));F=sorted(p['files'],key=lambda x:-os.path.getsize(x['path']));K=3;B=[[] for _ in range(K)];S=[0]*K
small=[x for x in F if os.path.getsize(x['path'])<1e5];big=[x for x in F if x not in small]
last=[x for x in big if 'mesh.txt' in x['as'][-9:] or 'design.mesh' in x['as'] or 'preview.mesh' in x['as']]
B[-1]+=last;S[-1]=sum(os.path.getsize(x['path']) for x in last);big=[x for x in big if x not in last]
for x in big:i=S.index(min(S));B[i].append(x);S[i]+=os.path.getsize(x['path'])
B[-1]+=small;print([len(b) for b in B],[round(s/2**20,1) for s in S],p['remove'])
for i,b in enumerate(B):json.dump(b,open('work/pub_%d.json'%i,'w'))
