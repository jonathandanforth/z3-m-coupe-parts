import sys;sys.path.insert(0,'work')
from vq import *
from PIL import ImageDraw,ImageFont
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
def strip(L,T,out,top=None,cols=None):
    w,h=L[0].size;k=cols or len(L);r=-(-len(L)//k);o=Image.new('RGB',(k*w+(k-1)*10,r*(h+44)+(56 if top else 0)),'#14161a');d=ImageDraw.Draw(o);y0=56 if top else 0
    if top:d.text((14,12),top,font=F(28),fill='white')
    for i,(x,t) in enumerate(zip(L,T)):X=(i%k)*(w+10);Y=y0+(i//k)*(h+44);d.text((X+12,Y+8),t,font=F(22),fill='#ffb070');o.paste(x,(X,Y+44))
    o.save(out,quality=90);print(o.size)
