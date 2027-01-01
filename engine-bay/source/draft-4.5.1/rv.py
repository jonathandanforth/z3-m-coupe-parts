"""whole model over a matched photo: photo | outlines | model. rv.py cam x0,y0,x1,y1 scale out [skip=a,b] [only=a,b] [g=.7]"""
import sys,os,json;A=sys.argv[1:];sys.argv=['x'];sys.path[:0]=['work','project/w/s2'];sys.path.append('work/t2');os.environ.setdefault('DISPLAY',':98')
from baf2 import *
import csv
from PIL import ImageDraw
CAM=dict(R=('project/w/s2/camr2p.npy','work/web/ru.png'),T=('work/camtdvp.npy','work/web/tdv.png'),H=('work/camhdp.npy','work/web/b8f58793.png'))
c,box,s,out=A[:4];K=dict(a.split('=') for a in A[4:]);box=tuple(map(int,box.split(',')));s=float(s);g=float(K.get('g',.75))
t,f,pp,ph=CC(*CAM[c]);D='project/w/d3/stl/';N='work/n51/';P=[r for r in csv.DictReader(open('work/ex45/parts.csv'))]
sk=set(K.get('skip','').split(','));on=set(K['only'].split(',')) if 'only' in K else None;S=[]
for r in P:
    n=r['name']
    if n in sk or (on and n not in on):continue
    if r['option_group'] and not(r['option'] in('stock','on') or 'cover' in r['option_group']):continue
    fn=next(x for x in(N+n+'.stl',AL+n+'.stl',D+n+'.stl') if os.path.exists(x));m=trimesh.load(fn);v=t(np.asarray(m.vertices,float));q=v[v[:,2]>30]
    if not len(q):continue
    p=np.array(pp)+f*q[:,:2]/q[:,2:]
    if (p.max(0)<np.array(box[:2])).any() or (p.min(0)>np.array(box[2:])).any():continue
    S.append((v,m.faces,r['color']))
    if 'mirrored' in r['side']:
        w=np.asarray(m.vertices,float)*(-1,1,1);S.append((t(w),m.faces[:,::-1],r['color']))
I,Z=shot(S,box,s,f,pp=pp);im=Image.open(ph).convert('RGB').crop(box).resize((I.shape[1],I.shape[0]),3).point(lambda q:min(255,int(255*(q/255)**g)))
E=np.array(im);E[edge(I,Z)]=(0,235,255);h,w=I.shape[:2];o=Image.new('RGB',(w*3+12,h));o.paste(im,(0,0));o.paste(Image.fromarray(E),(w+6,0));o.paste(Image.fromarray(I),(2*w+12,0));d=ImageDraw.Draw(o)
for k in range(3):
    for x in range((box[0]//50+1)*50,box[2],50):X=(x-box[0])*s+k*(w+6);d.line((X,0,X,8),fill='yellow');d.text((X+2,6),str(x),fill='yellow')
    for y in range((box[1]//50+1)*50,box[3],50):Y=(y-box[1])*s;d.line((k*(w+6),Y,k*(w+6)+8,Y),fill='yellow');d.text((k*(w+6)+10,Y-6),str(y),fill='yellow')
o.save(out);print(o.size,len(S))
