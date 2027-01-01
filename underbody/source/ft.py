import body,re,inspect
from lib import *
src=inspect.getsource(body.fl).split('\n',2)[2]
src=src.replace('def fl():','')
import types
g=dict(vars(body)); 
code=inspect.getsource(body.fl); code=code[code.index('def fl'):]
code=code.replace("for q in flat[1:]+sh: o=o.fuse(q)","for i,q in enumerate(flat[1:]+sh):\n        print(i,q.isValid(),q.Volume(),len(q.Solids()),flush=True); o=o.fuse(q); print(' ->',len(o.Solids()),o.isValid())")
exec(code,g); print(g['fl']().Volume())
