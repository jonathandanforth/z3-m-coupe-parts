import os,hashlib,shutil,csv
h=lambda p:hashlib.md5(open(p,'rb').read()).hexdigest()
a='work/w/hand/car/';D='lights/';b=D+'car/';old=D+'superseded-headlight-draft-3.1/'
A=set(os.listdir(a));B=set(os.listdir(b));print('missing',sorted(B-A),'added',sorted(A-B))
ch=sorted({f[:-4] for f in A if f.endswith('.stl') and (f not in B or h(a+f)!=h(b+f))})
os.makedirs(old,exist_ok=True);n=0
for s in ch:
    for e in('.stl','.step'):
        if (s+e) in B: shutil.copy2(b+s+e,old+s+e)
        if (s+e) in A: shutil.copyfile(a+s+e,b+s+e);n+=1
        elif (s+e) in B: print('stale step',s+e)
open(old+'DO-NOT-USE.txt','w').write('Headlight 3.1: the hidden top of the cover is flat and 20 mm deep; the real one slopes and is 28 to 50 mm deep. Use ../car/ instead.\n')
shutil.copyfile('work/w/hand/parts.csv',D+'parts.csv')
json=__import__('json');json.dump(ch,open('work/w/changed.json','w'));print(len(ch),n)
for s in ch: assert h(a+s+'.stl')==h(b+s+'.stl')
print(sorted(x for x in ch if 'high_brake' in x or 'headlight' in x))
