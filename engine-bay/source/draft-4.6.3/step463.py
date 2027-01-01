import sys;sys.path[:0]=['project/w/cad3/sheets','project/w/s2']
import os,time
from multiprocessing import Pool
from sdfkit import step
N='work/n463/'
def one(n):
    t=time.time()
    try:step(N+'stl/'+n+'.stl',N+'step/'+n+'.step');return n,round(time.time()-t),os.path.getsize(N+'step/'+n+'.step')//1000
    except Exception as e:return n,'FAILED',str(e)[:200]
if __name__=='__main__':
    A=sys.argv[1:] or sorted(f[:-4] for f in os.listdir(N+'stl'))
    with Pool(3) as p:
        for r in p.imap_unordered(one,A):print(r,flush=True)
