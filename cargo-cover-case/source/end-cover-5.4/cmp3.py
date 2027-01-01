exec(open('cmp1.py').read().split("k1=dict")[0])
import sys;sys.path.insert(0,'project/w/case')
from cover import POSE,build
import cadquery as cq
from scipy.spatial.transform import Rotation as Ro
R=Ro.from_euler('xyz',POSE[3:],degrees=True)
def loc_(f):
    m=pv.read(f);m.points=R.inv().apply(np.asarray(m.points)-np.array(POSE[:3]));return m
new=loc_('project/w/case/out/cargo_cover_case_end_left.stl');old=loc_('project/w/case/out_d53/cargo_cover_case_end_left.stl')
k1=dict(color='#7c828a',smooth_shading=True,split_sharp_edges=True,specular=.25)
V_=[((-.28,.12,-.95),(-1,0,0)),((-.75,-.1,-.65),(0,0,1)),((.3,.75,-.6),(0,0,1))]
from PIL import Image,ImageDraw,ImageFont
F_=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
W=Image.new('RGB',(2700,2560),'white');d=ImageDraw.Draw(W)
rows=[('The five real pieces, put back together (your photo laid on the scan)',[(m,dict(texture=T,lighting=False)) for m in D.values()]),('New end cover, draft 5.4: pockets as on the real part, thicker walls inside',[(new,k1)]),('Old end cover, draft 5.3',[(old,k1)])]
y=20
for t,ms in rows:
    d.text((40,y),t,font=F_(40),fill='#111');y+=60
    for i,(dd,u) in enumerate(V_):
        im=shot(ms,dd,u)[:,::-1][120:860];W.paste(Image.fromarray(im),(i*900,y))
    y+=770
W=W.crop((0,0,2700,y));W.save('end-cover-5.4-inside.png');print(W.size)
# car photos: before and after
