import sys; sys.path[:0]=['work/ov','work/w']
from crops import *
from h2 import TB
W=Image.new('RGB',(1800,1200)); i=0
for n in ['z17a','z17b','z23','z63','z50a','z50b','z49a','z49b']:
  for s in (1,-1):
    try: c,im=cc(n)
    except Exception as e: print(n,e); break
    q=proj(c,np.array([[s*TB[0],-384,z] for z in (569,584,599)]+[[s*x,-440,z] for x,z in ((620,520),(620,605),(715,605))],float)); 
    if not (0<q[0][0]<im.width and 0<q[0][1]<im.height): continue
    w=np.ptp(q[3:],0).max()*1.5; 
    if w<25: continue
    a=im.crop(tuple((q[1]-w/2).tolist()+(q[1]+w/2).tolist())).resize((590,590),Image.LANCZOS); d=ImageDraw.Draw(a); k=590/w
    for j,p in enumerate(q): u=(p-q[1])*k+295; d.ellipse([u[0]-4,u[1]-4,u[0]+4,u[1]+4],outline=[(255,0,0),(255,255,0),(0,255,0),(0,255,255),(0,255,255),(0,255,255)][j],width=2)
    d.text((5,5),n+str(s)+f' {w:.0f}',fill=(255,0,255)); print(n,s,w)
    if i<6: W.paste(a,(i%3*600,i//3*600)); i+=1
W.save('out/tb.png')
