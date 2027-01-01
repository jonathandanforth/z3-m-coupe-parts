"""before (4.5) and after (4.5.1) of the changed parts over a matched photo; only what is visible is outlined"""
import sys,os,csv;W_=sys.argv[1];sys.argv=['x'];sys.path[:0]=['work','project/w/s2'];sys.path.append('work/t2');os.environ.setdefault('DISPLAY',':98')
from baf2 import *
from notes51 import C as CH
VW={'front':(('project/w/s2/camr2p.npy','work/web/ru.png'),(0,440,940,935),2.1,.7,'Engine bay from the front'),'above':(('work/camtdvp.npy','work/web/tdv.png'),(470,240,1930,1160),1.35,.5,'Engine bay from above')}
cam,box,s,g,ti=VW[W_];t,f,pp,ph=CC(*cam);D='project/w/d3/stl/';B='project/w/d3_45/stl/';P=list(csv.DictReader(open('work/ex451/parts.csv')))
def scene(old,only=False):
    S=[]
    for r in P:
        n=r['name']
        if only and n not in CH:continue
        if r['option_group'] and not(r['option'] in('stock','on') or 'cover' in r['option_group']):continue
        m=trimesh.load((B if old and n in CH else D)+n+'.stl');v0=np.asarray(m.vertices,float)
        for q in((1,1,1),)+(((-1,1,1),) if 'mirrored' in r['side'] else ()):
            v=t(v0*np.array(q));w=v[v[:,2]>30]
            if not len(w):continue
            p=np.array(pp)+f*w[:,:2]/w[:,2:]
            if (p.max(0)<np.array(box[:2])).any() or (p.min(0)>np.array(box[2:])).any():continue
            S.append((v,m.faces if q[0]>0 else m.faces[:,::-1],r['color']))
    return S
im=Image.open(ph).convert('RGB');L=[]
for old in(1,0):
    I,Z=shot(scene(old),box,s,f,pp=pp);J,Y=shot(scene(old,True),box,s,f,pp=pp);p=im.crop(box).resize((I.shape[1],I.shape[0]),3).point(lambda q:min(255,int(255*(q/255)**g)))
    Zf=np.where(np.isfinite(Z),np.abs(Z),1e9);Yf=np.where(np.isfinite(Y),np.abs(Y),1e9);vis=binary_dilation((Yf<1e8)&(Yf<=Zf+3),iterations=1);e=binary_dilation(edge(J,Y),iterations=2)&vis;print(old,vis.sum(),e.sum());E=np.array(p);E[e]=(255,70,40) if old else (0,235,255);L.append((Image.fromarray(E),I))
A=[(p,'Photo'),(L[0][0],'Before (4.5): outlines of the changed parts'),(L[1][0],'After (4.5.1): outlines of the changed parts'),(Image.fromarray(L[1][1]),'Model 4.5.1 from the same camera')]
w,h=p.size;F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20);o=Image.new('RGB',(2*w+8,2*h+102),'#16181b');d=ImageDraw.Draw(o);d.text((10,6),ti+'. Another car, reference only. Airbox, washer hoses, seal of the control unit box, front cover, vacuum pipe.',fill='#eee',font=F)
for i,(q,c) in enumerate(A):
    x=(i%2)*(w+8);y=34+(i//2)*(h+38);d.text((x+10,y+3),c,fill=('#ddd','#ff6a4a','#36e6ff','#ddd')[i],font=F);o.paste(q,(x,y+30))
o.save(f'work/baf/{W_}51.png');print(o.size)
