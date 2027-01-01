import subprocess,sys,os,trimesh,shutil
from multiprocessing import Pool
sys.path.insert(0,'project/w/s2');import notes46
L='project/w/d3/light/'
def f(n):
    if not os.path.exists(L+n+'.stl'):return n+' none'
    r=subprocess.run(['python3','work/t2/big.py',L+n+'.stl',f'work/sp/{n}.stl','70','.02'],capture_output=True,text=True)
    if r.returncode:return n+' '+r.stderr[-200:]
    a=trimesh.load(L+n+'.stl');b=trimesh.load(f'work/sp/{n}.stl')
    if b.is_watertight:
        if len(b.faces)!=len(a.faces):shutil.copyfile(f'work/sp/{n}.stl',L+n+'.stl');return f'{n} {len(a.faces)} -> {len(b.faces)}'
        return ''
    return f'{n} OPEN {len(a.faces)} {len(b.faces)}'
if __name__=='__main__':
    os.makedirs('work/sp',exist_ok=True)
    with Pool(4) as p:print([x for x in p.imap_unordered(f,sorted(notes46.NEW)) if x])
