"model render beside the photo, same camera"
from sheet import *
import os
def pair(L,out):
    R=[(Image.open(f'ph/{n}.jpg').convert('RGB'),Image.open(r).convert('RGB')) for n,r,*_ in L]; R=[tuple(q.resize((1210,907),3).crop(L[i][2]).resize((1210,int(1210*(L[i][2][3]-L[i][2][1])/(L[i][2][2]-L[i][2][0]))),3) for q in R[i]) if len(L[i])>2 else R[i] for i in range(len(R))]; w=1210; b=Image.new('RGB',(w*2+10,60+sum(a.height+10 for a,_ in R)),(24,24,26)); d=ImageDraw.Draw(b); d.text((16,12),'Photo',(255,255,255),F); d.text((w+26,12),'Model, same camera',(255,255,255),F); y=60
    for a,r in R: b.paste(a,(0,y)); b.paste(r.resize(a.size,3),(w+10,y)); y+=a.height+10
    b.save(out,quality=88); print(b.size)
pair([('z50b','out/H50.png'),('z17b','out/H17.png',(60,60,1150,440))],'out/RP_head.jpg')
pair([('r40L','out/R40.png'),('r51L','out/R51.png')],'out/RP_tail.jpg')
