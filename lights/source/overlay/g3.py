import sys; sys.path[:0]=['work/ov','work/w','work/w/src31']
from crops import *; from newsurf import Yn; import newface_d3 as old
from h2 import L0,fair; from shapely.geometry import Polygon
W=[]
for n,s in (('z50a',1),('z49b',-1)):
    p,im=cc(n); im=im.convert('RGB'); a=im.copy(); d=ImageDraw.Draw(a)
    for q,c in ((fair(Polygon(old.COVER),3.),(255,0,0)),(L0,(0,255,0))):
        e=np.array([q.exterior.interpolate(t).coords[0] for t in np.arange(0,q.length,1.)]); uv=proj(p,np.c_[e[:,0]*s,Yn(e[:,0],e[:,1]),e[:,1]]); d.line([tuple(u) for u in uv],fill=c,width=2)
    r=Image.open(f'work/w/n_{n}.png').convert('RGB').resize(im.size); W+=[a,r]
w,h=W[0].size; o=Image.new('RGB',(2*w,2*h)); [o.paste(q,(i%2*w,i//2*h)) for i,q in enumerate(W)]; o.save('out/g3.jpg',quality=90)
