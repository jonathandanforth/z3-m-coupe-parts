import sys;sys.argv=['x'];sys.path.insert(0,'work')
from ov5 import *
from ef2 import loc
FL=np.load('work/panfloor.npy')
L=np.array([np.ravel(loc(np.array([[a,b,184.]]))) for a,b in FL]);p=px5(L)
for (a,b),l,q in zip(FL,L,p):print((round(a),round(b)),'loc',l.round(0),'px',q.round(0))
print(open('work/pickup45.py').read()[:1500] if __import__('os').path.exists('work/pickup45.py') else '')
