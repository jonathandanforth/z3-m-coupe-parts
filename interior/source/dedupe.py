"""Drops from each module's part list the parts that another module makes now (base.MOVED), so that no part is listed twice."""
import json,os,collections
from base import MOVED
C=collections.Counter()
for m in('cargo','cargorail','fuelpump','cargonet','console','trim','place','seats','frames','doors','doors2','doorback','footwell','pedals','controls','column','knob','shifter','wheel','lining','wraps','trims2','carpets','small','hidden','partition'):
    f=f'work/w/out/{m}.json'; d=json.load(open(f)); k=[q for q in d if MOVED.get(q['name'],m)==m]
    if len(k)<len(d): print(m,'dropped',[q['name'] for q in d if q not in k]); json.dump(k,open(f,'w'),indent=1)
    C.update(q['name'] for q in k)
print('twice',[n for n,c in C.items() if c>1],'parts',len(C))
