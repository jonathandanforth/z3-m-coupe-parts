import sys;sys.path[:0]=['work/t2'];sys.argv=['x'];import desl2,os,shutil,trimesh
from sliver import st
from multiprocessing import Pool
def s(n):
    try:return n,st(trimesh.load(desl2.D+n+'.stl'))
    except Exception as e:return n,(-1,str(e))
if __name__=='__main__':
    for f in os.listdir('work/desl'):os.remove('work/desl/'+f)
    L=sorted((f[:-4] for f in os.listdir(desl2.D)),key=lambda n:-os.path.getsize(desl2.D+n+'.stl'))
    os.makedirs('work/light_before_desl46',exist_ok=True)
    with Pool(4) as p:
        q=[(n,a) for n,a in p.imap_unordered(s,L,4) if a[0]>60];q.sort(key=lambda x:-x[1][0]);print(len(q),[(n,round(a[0])) for n,a in q[:25]],flush=True)
        for r in p.imap_unordered(desl2.one,[n for n,_ in q],1):
            if float(r[1].split()[4])>300:print(*r,flush=True)
    F=os.listdir('work/desl')
    for f in F:
        if not os.path.exists('work/light_before_desl46/'+f):shutil.copyfile(desl2.D+f,'work/light_before_desl46/'+f)
        shutil.copyfile('work/desl/'+f,desl2.D+f)
    print('done',len(F))
