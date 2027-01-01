import sys,glob
from PIL import Image,ImageDraw,ImageOps
out,cols,w,h=sys.argv[1],*map(int,sys.argv[2:5]);F=sys.argv[5:];n=len(F);b=Image.new('RGB',(cols*w,-(-n//cols)*h))
for i,f in enumerate(F):
    try: m=ImageOps.exif_transpose(Image.open(f)).convert('RGB')
    except Exception as e: print(f,e); continue
    s=m.size; m.thumbnail((w,h)); d=ImageDraw.Draw(m); d.text((5,5),f.split('/')[-1]+str(s),fill='red'); b.paste(m,(i%cols*w,i//cols*h))
b.save(out)
