import sys,os;sys.path.insert(0,'/home/user/w/s2');os.chdir('/home/user/w/s2')
from persp import *
from PIL import Image,ImageDraw,ImageFont
from reg_all import allparts
import trimesh,glob
R=allparts();R.pop('front-duct-cover');D='/home/user/w/d3/stl/'
def ms(air=None,covers=False):
    o=[]
    for n,r in R.items():
        if r['group'] and not((air and r['group'].endswith(air)) or (covers and 'engine covers' in r['group'])):continue
        m=trimesh.load(D+n+'.stl');o.append((pv.wrap(m),r['color']))
        if r['side']=='left':q=m.copy();q.apply_transform(np.diag([-1,1,1,1]));q.invert();o.append((pv.wrap(q),r['color']))
    return o
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',34)
def lab(im,t):
    d=ImageDraw.Draw(im);w=d.textlength(t,font=F);d.rectangle((0,0,w+36,56),fill='#15181c');d.text((18,9),t,font=F,fill='white');return im
V={'whole-bay':((-330,-1050,1500),(-20,60,640),44),'right-side':((-820,-620,1250),(-480,30,650),42),'control-unit-box':((-820,-60,1230),(-500,370,690),36),'left-side':((640,-620,1250),(330,40,620),46)}
if __name__=='__main__':
    P='/home/user/w/pic4/';m=ms()
    for k,(e,f,v) in V.items():
        a=Image.fromarray(shot(e,f,v,(1300,1000)));b=Image.fromarray(shot(e,f,v,(1300,1000),models=m,scan=False));c=Image.new('RGB',(2620,1000),'white');c.paste(lab(a,'Your scan'),(0,0));c.paste(lab(b,'Model'),(1320,0));c.save(P+k+'.jpg',quality=90)
    for air,cv in(('stock',0),('growl',0),('stock',1)):
        Image.fromarray(shot((520,-1250,1650),(20,40,600),42,(2200,1500),models=ms(air,cv),scan=False)).save(P+('engine-covers-on' if cv else f'engine-bay-{air}-airbox')+'.jpg',quality=90)
    Image.fromarray(shot((760,-820,1330),(330,-60,640),34,(2200,1500),models=ms('stock',1),scan=False)).save(P+'stock-airbox-close.jpg',quality=90)
