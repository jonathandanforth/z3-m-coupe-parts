import json,os
p=json.load(open('work/pub.json'));F=sorted(p['files'],key=lambda x:-os.path.getsize(x['path']));B=[[],[]];S=[0,0]
small=[x for x in F if os.path.getsize(x['path'])<2e5];big=[x for x in F if x not in small]
for x in big:i=S.index(min(S));B[i].append(x);S[i]+=os.path.getsize(x['path'])
B[1]+=small;print([len(b) for b in B],[s/1e6 for s in S],p['remove'])
json.dump({'a':B[0],'b':B[1],'remove':p['remove']},open('work/pub2.json','w'))
