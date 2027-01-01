import sys,json;sys.path.insert(0,'/home/user/w/cad3')
import importlib,glob,os
os.chdir('/home/user/w/cad3')
import preg
import run
json.dump({n:r['color'] for n,r in preg.R.items()},open('/home/user/w/s2/newcol.json','w'))
print(' '.join(n for n,r in preg.R.items() if r['fn'].__module__.startswith('p3_z')))
