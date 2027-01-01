import shutil,filecmp,os,sys,glob
from concurrent.futures import ThreadPoolExecutor as T
S='work/ex45/';D='engine-bay/';O=D+'old-draft-4.4/';B='project/w/d3_44/'
N=open('project/w/s2/names_45.txt').read().split();G='condenser-arm water-outlet'.split()
K=(('stl','stl','stl'),('step','step','step'),('light-stl','stl','light'))
bad=[];CH={}
def same(a):
    k,b,f=a;return a,filecmp.cmp(S+k+'/'+f,B+b+'/'+f,False)
J=[]
for k,e,b in K:
    x,y=set(os.listdir(S+k)),set(os.listdir(B+b));J+=[(k,b,f) for f in x&y]
    if {f[:-len(e)-1] for f in x-y}-set(N):bad.append(sorted(x-y)[:9])
    if {f[:-len(e)-1] for f in y-x}!=set(G):bad.append(sorted(y-x)[:9])
    CH[k]={f for f in x-y}
with T(8) as t:
    for (k,b,f),q in t.map(same,J):
        if not q:
            CH[k].add(f)
            if os.path.splitext(f)[0] not in N:bad.append(k+'/'+f)
print('unexpected',bad[:20],len(bad),{k:len(v) for k,v in CH.items()})
if bad and 'force' not in sys.argv or 'go' not in sys.argv:sys.exit()
for k in('stl','step','light-stl','pictures','side-by-side'):os.makedirs(O+k,exist_ok=True)
def mv(a):
    if os.path.exists(D+a) and not os.path.exists(O+a):os.rename(D+a,O+a)
W=[f'{k}/{f}' for k in CH for f in sorted(CH[k])]
with T(12) as t:
    list(t.map(mv,W+[f'{k}/{n}.{e}' for k,e,_ in K for n in G]))
    list(t.map(lambda a:shutil.copyfile(S+a,D+a),W))
for f in('README.md','parts.csv'):mv(f)
P='project/w/pic45/'
for f in os.listdir(P):
    k='side-by-side' if f in('control-unit-box.jpg','left-side.jpg','right-side.jpg','whole-bay.jpg') else 'pictures'
    mv(k+'/'+f);shutil.copyfile(P+f,D+k+'/'+f)
mv('pictures/engine-covers-on.jpg')
shutil.copyfile(S+'parts.csv',D+'parts.csv');shutil.copyfile('work/README45.md',D+'README.md');print('ok',len(W))
