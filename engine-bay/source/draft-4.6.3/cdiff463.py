"""clash list of the changed parts beside that of 4.6.2; prints only what is new or grew"""
import sys,os,re,ast,subprocess
import numpy as np
sys.path[:0]=['work']
N='work/n463/stl/';O='work/o463/stl/';os.makedirs(O,exist_ok=True);D='project/w/d3/stl/'
for f in os.listdir(O):os.remove(O+f)
for f in os.listdir(N):
    if os.path.exists(D+f):os.link(D+f,O+f) if 0 else __import__('shutil').copy(D+f,O+f)
s=open('project/w/s3/clash463.py').read();open('work/clasho.py','w').write(s.replace('work/n463','work/o463'))
def run(f):
    R={}
    for l in subprocess.run(['python3',f],capture_output=True,text=True,cwd='project/w/s3').stdout.splitlines():
        n,_,r=l.partition(' ')
        for v,m,c in ast.literal_eval(r):R[tuple(sorted((n,m)))]=(v,c)
    return R
a=run('work/clasho.py');b=run('project/w/s3/clash463.py')
from lo import L
for k,(v,c) in sorted(b.items(),key=lambda x:-x[1][0]):
    w=a.get(k,(0,))[0]
    if v>w+3:print(v,'was',w,k,np.round(L(np.array([c],float))[0]).tolist())
print('gone or smaller:',[(k,v[0],b.get(k,(0,))[0]) for k,v in a.items() if b.get(k,(0,))[0]<v[0]-30])
