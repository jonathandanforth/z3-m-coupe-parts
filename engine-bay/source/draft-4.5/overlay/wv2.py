import sys;sys.path.insert(0,'work')
from cvv import *
N=['washer-tank','washer-tank-cap','washer-tank-mark','washer-tank-strainer','washer-pump','washer-pump-grommet','washer-hose-main','washer-hose-rear','timing-cover','timing-cover-bolts','oil-filter-cap','front-panel','radiator','radiator-foam','condenser-grommets','condenser-spacers','condenser-mount-screws','condenser-body-nuts','cable-duct','cable-duct-lid','duct-strap-left','duct-strap-right','duct-strap-bolts','duct-boot','duct-bellows','duct-hose']
import rcam
_t=rcam.table
def tb(*a,**k):
    o=[]
    for m,c,n in _t(*a,**k):
        c={'washer-tank':'#c9c3a4','washer-tank-mark':'#c9c3a4','washer-tank-cap':'#cfc08c'}.get(n,c);o.append((m,c,n))
    return o
rcam.table=tb
M=scene(N,extra=(('radiator-end-bars','#e4e4e0'),('radiator-end-clips','#cfd2d4')),drop=('condenser-arm',))
import pickle
if __name__=='__main__':
    a=panels(*T,(585,810,925,1155),3.6,1.,M=M);b=panels(*R,(20,555,190,768),5.83,.9,M=M)
    x=list(a[1:3])+list(b[1:3]);h=min(q.height for q in x);o=Image.new('RGB',(sum(q.width for q in x)+18,h));p=0
    for q in x:o.paste(q,(p,0));p+=q.width+6
    o.save('work/web/c1.png');print(o.size)
