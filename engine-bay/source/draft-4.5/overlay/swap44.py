import shutil,filecmp,os,sys
from concurrent.futures import ThreadPoolExecutor as T
S='work/ex44/';D='engine-bay/';O=D+'old-draft-4.3.1/';B='project/w/d3_431/'
N=open('project/w/s2/names_44.txt').read().split();G='hood-stop cam-adjuster-plug cam-adjuster-plug-clip'.split()
K=(('stl','stl','stl'),('step','step','step'),('light-stl','stl','light'))
bad=[]
for k,e,b in K:
    x,y=set(os.listdir(S+k)),set(os.listdir(B+b))
    for f in x&y:
        if not filecmp.cmp(S+k+'/'+f,B+b+'/'+f,False) and f[:-len(e)-1] not in N:bad.append(k+'/'+f)
    if {f[:-len(e)-1] for f in x-y}-set(N):bad.append(x-y)
    if {f[:-len(e)-1] for f in y-x}!=set(G):bad.append(y-x)
print('unexpected',bad[:8],len(bad))
if bad or 'go' not in sys.argv:sys.exit()
for k in('stl','step','light-stl','pictures','side-by-side'):os.makedirs(O+k,exist_ok=True)
def mv(a):
    k,e,n=a;f=f'{k}/{n}.{e}'
    if os.path.exists(D+f) and not os.path.exists(O+f):os.rename(D+f,O+f)
def cp(a):shutil.copyfile(*a)
with T(8) as t:
    list(t.map(mv,[(k,e,n) for k,e,_ in K for n in N+G]))
    list(t.map(cp,[(S+f'{k}/{n}.{e}',D+f'{k}/{n}.{e}') for k,e,_ in K for n in N]))
for f in('README.md','parts.csv'):
    if not os.path.exists(O+f):os.rename(D+f,O+f)
P='project/w/pic44/'
for f in os.listdir(P):
    k='side-by-side' if f in('control-unit-box.jpg','left-side.jpg','right-side.jpg','whole-bay.jpg') else 'pictures'
    if os.path.exists(D+k+'/'+f) and not os.path.exists(O+k+'/'+f):os.rename(D+k+'/'+f,O+k+'/'+f)
    shutil.copyfile(P+f,D+k+'/'+f)
shutil.copyfile(S+'parts.csv',D+'parts.csv');shutil.copyfile('work/README44.md',D+'README.md');shutil.copyfile('work/pl/photo-parts-2026-12-29.csv',D+'photo-parts-2026-12-29.csv')
Q=D+'source/draft-4.4/';os.makedirs(Q,exist_ok=True);C='project/w/cad3/';W='project/w/s2/'
for f in('p3_zr.py','p3_zt.py','p3_zu.py','p3_zv.py'):shutil.copyfile(C+f,Q+f)
for f in os.listdir(C+'sheets'):
    if f in('panel44.py','tank44.py'):shutil.copyfile(C+'sheets/'+f,Q+f)
for f in('reg_all.py','page3.py','export3.py','names_44.txt','dry44.py','sync44.py','bund44.py'):
    if os.path.exists(W+f):shutil.copyfile(W+f,Q+f)
shutil.copyfile('work/pl/list.py',Q+'photo-parts-list.py');shutil.copyfile('work/pics44.py',Q+'pics44.py')
print('ok',os.listdir(Q))
