import os,sys
from PIL import Image,ImageDraw,ImageOps
Image.MAX_IMAGE_PIXELS=80_000_000
D='';L=[]
for f in sorted(os.listdir(D),key=lambda f:os.path.getmtime(D+f)):
    try:
        i=Image.open(D+f)
        if i.format not in('PNG','JPEG','WEBP','GIF','MPO'):continue
        i=ImageOps.exif_transpose(i).convert('RGB');s=i.size;i.thumbnail((300,300));L.append((f,i,s))
    except Exception as e:pass
print(len(L))
n=0
for k in range(0,len(L),35):
    c=Image.new('RGB',(7*300,5*325),'#222');d=ImageDraw.Draw(c)
    for j,(f,i,s) in enumerate(L[k:k+35]):x,y=(j%7)*300,(j//7)*325;c.paste(i,(x,y));d.text((x+4,y+304),f'{k+j} {f[:8]} {s[0]}x{s[1]}',fill='white')
    c.save(f'work/web/u/s{n}.jpg');n+=1
