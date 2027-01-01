# page copies of the STEP files with fewer digits (points 1e-5 mm, the rest 1e-10), so that the page can hold them; each is read back and compared with its original
import re,sys,os
from multiprocessing import Pool
S,D=os.environ['LS'],'work/w/plight13/'; os.makedirs(D,exist_ok=True)
num=re.compile(r'(?<![A-Za-z#_\d.])-?\d+\.\d*(?:E[+-]?\d+)?')
def fmt(v,n):
    s=f'{v:.{n}f}'.rstrip('0'); s='0.' if s in('-0.','0.') else s; return s[1:] if s.startswith('0.') and len(s)>2 and False else s
def line(l):
    if l.count("'")%2 or 'UNCERTAINTY' in l or 'FILE_' in l: return l
    n=5 if 'CARTESIAN_POINT' in l else 10
    return num.sub(lambda m:fmt(float(m[0]),n) if len(m[0])>n+3 or 'E' in m[0] else m[0],l)
def one(n):
    t=open(S+n+'.step').read(); h,d=t.split('DATA;',1); d=re.sub(r'\n *(?!#|ENDSEC|END-ISO)',' ',d); d='\n'.join(line(l) for l in d.split('\n')); open(D+n+'.step','w').write(h+'DATA;'+d)
    if len(t)<250000 and False: return n
    from build123d import import_step
    a,b=import_step(S+n+'.step'),import_step(D+n+'.step'); va,vb=a.volume,b.volume; ba,bb=a.bounding_box(),b.bounding_box(); e=max(abs(x-y) for x,y in zip([*ba.min,*ba.max],[*bb.min,*bb.max]))
    va1,vb1=a.is_valid,b.is_valid; va1=va1 if isinstance(va1,bool) else va1(); vb1=vb1 if isinstance(vb1,bool) else vb1(); ok=len(a.solids())==len(b.solids()) and abs(va-vb)<max(2,5e-4*va) and (vb1 or not va1) and e<.02
    if not ok: import shutil; shutil.copyfile(S+n+'.step',D+n+'.step')
    return n,ok,len(t),os.path.getsize(D+n+'.step'),round(va,2),round(vb,2),va1,vb1,round(e,4)
if __name__=='__main__':
    N=sys.argv[1:] or [f[:-5] for f in sorted(os.listdir(S),key=lambda f:-os.path.getsize(S+f))]
    with Pool(int(os.environ.get('NP','4'))) as p:
        T=[0,0]
        for r in p.imap_unordered(one,N,chunksize=1):
            T[0]+=r[2]; T[1]+=r[3]
            if not r[1] or r[2]>8e6: print(*r,flush=True)
        print('done',len(N),T)
