import sys; sys.argv=['x']
from rend import *
from gs import CB,prj
import trimesh,os
def stl(n,s): m=trimesh.load(f'out/trim_side_gill_{n}_{s}.stl'); m.merge_vertices(digits_vertex=4); return m.vertices.view(np.ndarray),m.faces.view(np.ndarray)
it={s:[(*stl('body',s),'yellow'),(*stl('chrome',s),'chrome'),(*stl('black',s),'black'),(*stl('badge_plate',s),'grey')] for s in('left','right')}
rows=[]
for k in('2680','2670','2740','2891','2840','2906'):
    c=CB[k]; p=c['p']; s='left' if p[3]>0 else 'right'; f,cx,cy=p[6:]; im=cv2.undistort(cv2.imread(f'bat/{k}.jpg'),np.array([[f,0,cx],[0,f,cy],[0,0,1.]]),np.array([c['k'],0,0,0]))
    X=np.array([[790.*(1 if s=='left' else -1),y,z] for y in(300,820) for z in(600,715)]); u=prj(c,X); a=(u.min(0)-10).astype(int); b=(u.max(0)+10).astype(int); t=950/(b[0]-a[0]); cr=cv2.resize(im[a[1]:b[1],a[0]:b[0]],None,fx=t,fy=t,interpolation=cv2.INTER_CUBIC); h,w=cr.shape[:2]
    R=cv2.Rodrigues(p[:3])[0]; r=render(it[s],R,-R@p[3:6],f*t,np.array([(cx-a[0]+.5)*t-.5,(cy-a[1]+.5)*t-.5]),w,h); e=cv2.Canny(cv2.cvtColor(r,6),40,110); o=cr.copy(); o[e>0]=(255,0,255); rows.append(np.hstack([cr,o,r]))
cv2.imwrite('carov.png',np.vstack(rows)); print(np.vstack(rows).shape)
