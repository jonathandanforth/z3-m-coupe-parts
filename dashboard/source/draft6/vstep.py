from wcad import *
import csv,trimesh
from multiprocessing import Pool
D='dashboard/'
def f(r):
    try:
        s=rd(D+r['step']); m=mesh(s,f'work/v_{r["name"]}.stl',.2,.4); t=trimesh.load(D+r['stl']); os.remove(f'work/v_{r["name"]}.stl'); return r['name'],float(abs(m.bounds-t.bounds).max()),m.volume/1e3,t.volume/1e3,len(smap(s,TopAbs_SOLID)),r['solids']
    except Exception as e: return r['name'],99.,0,0,0,repr(e)[:80]
if __name__=='__main__':
    with Pool(4) as p:
        for q in p.imap_unordered(f,list(csv.DictReader(open(D+'parts.csv')))):
            if q[1]>1 or abs(q[2]-q[3])>max(.6,.06*abs(q[3])) or str(q[4])!=q[5]: print('CHECK',q,flush=True)
    print('CHECK done')
