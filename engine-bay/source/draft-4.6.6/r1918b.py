import sys;sys.path[:0]=['work','project/w/s3']
from c1918 import *
p=np.load('work/c1918b.npy');S=2408/1600
print('plugs in 1600px',(proj(p,np.array([(136,-65,128.5),(-45,-65,128.5),(-136,-65,128.5),(-312,-65,128.5)]))/S).round(0).tolist())
d=lambda x,y:((150+x*.375)*S,(600+y*.375)*S)
for n,xy in(('plug front',(1850,815)),('plug 2',(1115,400)),('plug 3',(800,228)),('H1',(333,290)),('H2',(492,448)),('H3',(772,692)),('H4',(1080,862)),('H5 front pad',(1967,1180)),('hex',(533,212))):
    print(n,[on(p,d(*xy),1,q).tolist() for q in((-65,) if 'plug' in n else (-75,-85,-95,-105,-116))])
print('---')
from geo6 import foz
for q in(-90,-95,-100,-105,-110,-116):
    a=on(p,(440*S,862.5*S),1,q);b=on(p,(552*S,931*S),1,q);h1=on(p,d(333,290),1,q)
    hl=a[2]-68.5
    t=foz(np.array([-67.4,-269,125.5])-[a[0],q,hl])[0]
    print(q,'H3',a,'H4',b,'width',(b[0]-a[0]).round(1),'seat in frame from rear low bolt',t.round(1),'shape 4.6.5 photo',(np.array([11.1,-169.8,23.8])*(b[0]-a[0])/78).round(1))
