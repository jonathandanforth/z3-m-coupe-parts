"before and after sheets: photo, old model over it, new model over it"
import sys; sys.path[:0]=['work/ov','work/w']
import ov; from ov import *; import crops; from ovt import CR
from PIL import ImageDraw,ImageFont
F=ImageFont.truetype(glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)[0],30); NEW=ov.HL; OLD='work/w/out_d21/'
def get(n):
    if n in CR:
        v,x,y,w=CR[n]; p=np.load(f'work/ov/c{v}.npy').copy(); p[6]/=w; p[7]=(p[7]-x*1210)/w; p[8]=(p[8]-y*1210)/w; return p,Image.open(f'work/ov/ph/{n}.jpg').convert('RGB')
    p,im=crops.cc(n); return p,im
def ovl(p,im,G,col):
    W,H=im.size; A=np.asarray(im).copy()
    for g in G:
        i,_,_=render(p,[g],W,H); e=edges(i); e|=np.roll(e,1,0); A[e]=col(g[0])
    return Image.fromarray(A)
HC=lambda n:(0,255,255) if 'cover' in n else (255,0,255) if 'marker' in n or 'repeat' in n else (255,120,0) if 'turn' in n else (0,255,0)
TC=lambda n:(255,255,255) if 'clear' in n else (0,150,255) if 'gasket' in n else (0,255,0)
def load(d,kind,**k): ov.HL=d; G=lamps(kind,**k); ov.HL=NEW; return G
hk=dict(only=['headlight_cover.','headlight_cover','beam_lens_low','beam_lens_high','turn_lens']); f=lambda G:[g for g in G if 'floor' not in g[0] and 'roof' not in g[0]]
mk=[(n,*mesh(CAR+n+'.stl')) for n in('f_side_marker_left','f_side_marker_right','side_repeater_left','side_repeater_right')]
H0=f(load(OLD,'headlight',**hk))+mk; H1=f(load(NEW,'headlight',**hk))+load(NEW,'side_marker',only=['lens','gasket'])+load(NEW,'side_repeater',only=['lens','gasket'])
tk=dict(only=['lens','gasket']); T0=load(OLD,'taillight',**tk); T1=load(NEW,'taillight',**tk)
SIDE={'z63':('_l','_left')}
def mask(n,im):
    if n in PL: ImageDraw.Draw(im).polygon(PL[n],fill=(120,120,124))
PL={}
def sheet(rows,G0,G1,c,out,tt):
    R=[]
    for n in rows:
        p,im=get(n); k=SIDE.get(n); g=lambda G:[q for q in G if not k or not q[0].endswith(k)]; mask(n,im); R.append([im,ovl(p,im,g(G0),c),ovl(p,im,g(G1),c)])
    w=R[0][0].width; h=[max(i.height for i in r) for r in R]; b=Image.new('RGB',(w*3+20,sum(h)+len(h)*10+60),(24,24,26)); d=ImageDraw.Draw(b)
    for i,t in enumerate(tt): d.text((i*(w+10)+16,12),t,(255,255,255),F)
    y=60
    for r,hh in zip(R,h):
        for i,im in enumerate(r): b.paste(im,(i*(w+10),y))
        y+=hh+10
    b.resize((b.width*2//3,b.height*2//3),3).save(out,quality=88); print(out,b.size)
if __name__=='__main__':
    sheet(['z50a','z50b','z23','z63'],H0,H1,HC,'out/BA_head.jpg',['Photo','Before (draft 2.1)','After (draft 3)'])
    sheet(['r51L','r40L','r38L'],T0,T1,TC,'out/BA_tail.jpg',['Photo','Before (draft 2)','After (draft 3)'])
