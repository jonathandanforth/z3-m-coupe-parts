import sys,time;sys.path.insert(0,'work')
from ovpic import *;import rcam
from PIL import ImageDraw,ImageFont
t0=time.time();box=(10,8,932,915);s=1.3;v=np.load('project/w/s2/camr2p.npy');rcam.D='project/w/d3/light/';M=meshes(rcam.table());M.save('work/M45.vtp');print(time.time()-t0,M.n_cells,flush=True)
new,E,_=both(M,v,942,935,box,s);print(time.time()-t0,flush=True);ph=Image.open('work/web/ru.png').convert('RGB').crop(box).resize(E.shape[::-1],3)
rcam.D='project/w/d3_44/light/';old,_,_=both(meshes(rcam.table(covers=0,parts='work/ex44/parts.csv')),v,942,935,box,s)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26);w,h=ph.size;o=Image.new('RGB',(2*w+8,2*h+8),'#111')
for i,(im,t) in enumerate(((ph,'Photo of an S52'),(Image.fromarray(over(ph,E)),'Our model\'s edges laid over the photo'),(Image.fromarray(old),'Before (4.4)'),(Image.fromarray(new),'Now (4.5)'))):
    x,y=(i%2)*(w+8),(i//2)*(h+8);o.paste(im,(x,y));d=ImageDraw.Draw(o);b=d.textbbox((0,0),t,font=f);d.rectangle((x,y,x+b[2]+24,y+44),fill='#111');d.text((x+12,y+6),t,font=f,fill='white')
o.save('work/web/ovR.png');o.resize((o.width*2//3,o.height*2//3),3).save('work/web/ovRs.png');print(time.time()-t0)
