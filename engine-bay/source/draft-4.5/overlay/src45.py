import os,shutil,glob
from concurrent.futures import ThreadPoolExecutor as T
Q='engine-bay/source/draft-4.5/';J=[]
def add(fs,sub):
    for f in fs:
        if os.path.isfile(f) and os.path.getsize(f)<400000:J.append((f,Q+sub+'/'+os.path.basename(f)))
S='project/w/cad3/sheets/';W='project/w/s2/'
add([f for f in glob.glob(S+'*.py') if os.path.getmtime(f)>1798570000],'sheets')
add([W+f for f in('reg_all.py','notes45b.py','col45.py','page3.py','export3.py','page4.py','page4s.py','page4v.py','go4.sh','names_45.txt','persp.py')]+[f for f in glob.glob(W+'*.py') if os.path.getmtime(f)>1798570000],'pages')
add([f for f in glob.glob('work/cad3p/p3_*.py')+['work/cad3p/lib.py','work/cad3p/hlp.py']],'engine-inside')
add([f for f in glob.glob('work/*.py')+glob.glob('work/*.sh') if os.path.getmtime(f)>1798570000],'overlay')
add(glob.glob('work/t2/*.py'),'checks')
J=list(dict(((b,(a,b)) for a,b in J)).values())
if __name__=='__main__':
    for d in{os.path.dirname(b) for _,b in J}:os.makedirs(d,exist_ok=True)
    with T(8) as t:list(t.map(lambda a:shutil.copyfile(*a),J))
    print(len(J),sum(os.path.getsize(a) for a,_ in J)/1e6)
