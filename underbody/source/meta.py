import json,os,importlib
for m in('wheels','brakes','chassis','kw','susp','drive','drive2','body','lines','small','steel','trans','fuel2','hardw','line'):
    if os.path.exists(m+'.py'): importlib.import_module(m)
from lib import PARTS
json.dump({k:{a:b for a,b in v.items() if a!='fn'} for k,v in PARTS.items()},open('out/meta.json','w'),indent=0); print(len(PARTS))
