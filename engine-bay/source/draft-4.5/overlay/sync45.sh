set -e
cd project/w/s2; CAP=${CAP:-252} SW=0,1,1,0,0 python3 page3.py | tail -1
cd project/w/0224a615; python3 - <<'P'
import os,shutil,filecmp,json,hashlib
Q='project/w/q3/';P='project/';live=json.load(open('work/live.json'))
q=set(os.listdir(Q));p={f for f in os.listdir(P) if f.endswith(('.part.txt','.stl.txt')) or f=='main.asm.txt'}
for f in q:
    if f not in p or not filecmp.cmp(Q+f,P+f,False):shutil.copy(Q+f,P+f)
for f in p-q:os.remove(P+f)
P
node artifact-type/cli.mjs project --picture work/look.png 2>&1 | grep -i "error\|overlap\|refused\|too " | cut -c1-500 || true
python3 - <<'P'
import os,json,hashlib
live=json.load(open('work/live.json'));L={'project/'+f:hashlib.sha256(open('project/'+f,'rb').read()).hexdigest() for f in os.listdir('project')}
ch=[f for f in L if live.get(f)!=L[f]];gone=[f for f in live if f.startswith('project/') and f not in L]
s=sum(os.path.getsize(f) for f in ch);print('files',len(L),'changed',len(ch),round(s/1e6,1),'MB gone',len(gone),'other live',[f for f in live if not f.startswith('project/')])
json.dump({'files':[{'as':f,'path':'project/w/0224a615/'+f} for f in sorted(ch)],'remove':sorted(gone)},open('work/pub.json','w'))
P
