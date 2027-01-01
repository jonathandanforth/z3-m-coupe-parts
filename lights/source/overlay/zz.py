import sys
from PIL import Image,ImageDraw
# zz.py src x y w h zoom out step
s,x,y,w,h,z,o=sys.argv[1:8]; x,y,w,h=map(int,(x,y,w,h)); z=float(z); st=int(sys.argv[8]) if len(sys.argv)>8 else 50
im=Image.open(s).convert('RGB').crop((x,y,x+w,y+h)).resize((int(w*z),int(h*z)),3); d=ImageDraw.Draw(im)
for g in range(x//st*st+st,x+w,st): d.line([((g-x)*z,0),((g-x)*z,h*z)],fill=(0,170,190)); d.text(((g-x)*z+2,2),str(g),fill='yellow')
for g in range(y//st*st+st,y+h,st): d.line([(0,(g-y)*z),(w*z,(g-y)*z)],fill=(0,170,190)); d.text((2,(g-y)*z),str(g),fill='yellow')
im.save(o,quality=88)
