"""STEP files of the redrawn parts"""
import sys;sys.path[:0]=['project/w/cad3/sheets','project/w/s2']
import os,time,shutil
from multiprocessing import Pool
from sdfkit import step
N='work/n51/';S=N+'step/';C='project/w/cad3/out/'
def one(n):
    t=time.time()
    try:step(N+n+'.stl',S+n+'.step');return n,round(time.time()-t),os.path.getsize(S+n+'.step')//1000
    except Exception as e:return n,'FAILED',str(e)[:100]
if __name__=='__main__':
    A=sorted(f[:-4] for f in os.listdir(N) if f.endswith('.stl'))
    for n in A:
        if n.startswith('wiper-') and os.path.exists(C+n+'.step') and not os.path.exists(S+n+'.step'):shutil.copy(C+n+'.step',S+n+'.step')
    T=[n for n in (sys.argv[1:] or A) if sys.argv[1:] or not os.path.exists(S+n+'.step') or n not in ('oil-label',) and not n.startswith(('cowl-clip','plug-h','washer','wiper','intake-manifold-cap','intake-wire')) and os.path.getmtime(S+n+'.step')<os.path.getmtime(N+n+'.stl')]
    print(len(T),T,flush=True)
    with Pool(3) as p:
        for r in p.imap_unordered(one,T):print(r,flush=True)
