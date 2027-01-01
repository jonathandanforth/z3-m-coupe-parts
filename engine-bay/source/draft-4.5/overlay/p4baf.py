import sys;sys.argv=['x'];sys.path[:0]=['work','project/w/s2']
from p4ov import *
from PIL import ImageDraw,ImageFont
from scipy.ndimage import binary_dilation
box=(90,600,1700,1420);s=.62;PH=(np.radians(-43),np.radians(-66))
L=[];p=None
for new in(False,True):
    S=place(new,PH);I,Z=shot(S,box,s)
    if p is None:p=Image.open('work/p4r.png').convert('RGB').crop(box).resize((I.shape[1],I.shape[0]),3).point(lambda q:min(255,int(255*(q/255)**.7)))
    E=np.array(p);E[binary_dilation(edge(I,Z))]=(0,235,255) if new else (255,70,40);L.append((Image.fromarray(E),Image.fromarray(I)))
P=[(p,'Photo'),(L[0][0],'Before (4.4): outlines of the old model'),(L[1][0],'After (4.5): outlines of the corrected model'),(L[1][1],'Corrected model from the same camera')]
w,h=p.size;F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20);o=Image.new('RGB',(2*w+8,2*h+102),'#16181b');d=ImageDraw.Draw(o)
d.text((10,6),'Camshafts and their carriers. Another engine, reference only. Each loose part was placed on its own, since they lie apart on the table.',fill='white',font=F)
for i,(q,c) in enumerate(P):
    x=(i%2)*(w+8);y=34+(i//2)*(h+38);d.text((x+10,y+3),c,fill=('#ddd','#ff6a4a','#36e6ff','#ddd')[i],font=F);o.paste(q,(x,y+30))
o.save('work/baf/photo4.png');print(o.size,PH)
