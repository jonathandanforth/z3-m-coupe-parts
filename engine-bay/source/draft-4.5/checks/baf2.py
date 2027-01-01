"""before (4.4) and after (4.5) outlines over a matched photo. baf2.py view..."""
import sys,os,json;VS=sys.argv[1:];sys.argv=['x'];sys.path[:0]=['work','project/w/s2'];sys.path.append('work/t2');os.environ.setdefault('DISPLAY',':98')
import numpy as np,trimesh
from PIL import Image,ImageDraw,ImageFont
from scipy.spatial.transform import Rotation as Ro
from ov5 import shot,L2C,F5
from bv import edge,camera
from ef2 import loc
from scipy.ndimage import binary_dilation
R_=json.load(open('work/R45.json'));BE='project/w/d3_44/stl/';AF='project/w/d3/stl/';AL='project/w/d3/light/'
def carcam(f):
    c=np.load(f);R=Ro.from_rotvec(c[1:4]).as_matrix();return lambda v:(v-c[4:7])@R.T,c[0],((c[8],c[9]) if len(c)>9 else None)
def engcam(k):
    c,ph=camera(k);R=Ro.from_rotvec(np.asarray(c[1:4],float)).as_matrix();pp=(c[8],c[9]) if len(c)>9 else tuple(np.ravel(c[8]));return (lambda v:(loc(v)-np.asarray(c[4:7],float))@R.T),float(c[0]),pp,ph
def p6():
    q=np.load('work/p6case.npy');R=Ro.from_rotvec(q[:3]).as_matrix();return lambda v:loc(v)@R.T+q[3:6]
def P1(k):t,f,pp,ph=engcam(k);return t,f,pp,ph
def CC(f,ph):t,F,pp=carcam(f);s=Image.open(ph).size;return t,F,pp or (s[0]/2,s[1]/2),ph
ENG='engine-block core-plugs head-gasket cylinder-head valve-cover timing-cover lower-timing-case crankshaft crank-seal-front'
V={'photo1':(lambda:P1(1),ENG,'Dismantled engine, intake side',.85),
 'photo2':(lambda:P1(2),ENG+' upper-timing-case-nuts','Dismantled engine, front corner',.85),
 'photo3':(lambda:P1(3),'engine-block pistons','Bare block from above, head off',.8),
 'photo5pan':(lambda:(lambda v:L2C(loc(v)),F5,(768,1024),'work/web/a6ae0165.png'),'oil-pan oil-pump oil-pickup','Oil pan, pump and pickup',.7),
 'photo5intake':(lambda:CC('work/camp5.npy','work/web/a6ae0165.png'),'intake-manifold','Intake manifold upside down',.7),
 'photo6':(lambda:(p6(),1520.,(768,1024),'work/web/e719a83d.png'),'lower-timing-case','Lower timing case',.8),
 'hood':(lambda:CC('work/camhdp.npy','work/web/b8f58793.png'),'brake-reservoir brake-reservoir-cap brake-booster brake-master-cylinder fuse-box fuse-box-lid engine-cover-left engine-cover-right cable-duct','Rear of the engine bay, hood up',.6),
 'front':(lambda:CC('project/w/s2/camr2p.npy','work/web/ru.png'),'intake-manifold engine-cover-left engine-cover-right engine-cover-caps timing-cover brake-reservoir brake-reservoir-cap dipstick oil-filter-housing','Engine bay from the front, S52 car',.8),
 'above':(lambda:CC('work/camtdvp.npy','work/web/tdv.png'),'intake-manifold engine-cover-left engine-cover-right engine-cover-caps timing-cover brake-reservoir brake-reservoir-cap dipstick','Engine bay from above',.45)}
NOTE={'photo1':'This engine has a different valve cover, so that outline differs. Studs and pistons here are aftermarket; the model keeps the stock ones.',
'photo2':'This engine has a different valve cover, so that outline differs.',
'photo3':'The long studs here are aftermarket, and the pistons stand at another crank angle.',
'photo5pan':'The bolt spacing, pickup and front pocket were taken from this photo.',
'photo5intake':'A different intake: only its flange, stud holes and port seals were used.',
'photo6':'Ring, seal, bolt lugs and depth were taken from this photo.',
'hood':'Booster, reservoir, duct lid and fuse box lid were corrected.','front':'','above':'The filler opening sits about 2 cm off here; the front photo and the scan agree with the model.'}
def run(k,box=None,scale=None,tag=''):
    mk,names,title,g=V[k];t,f,pp,ph=mk();im=Image.open(ph).convert('RGB');W,H=im.size;out={}
    for nm,D in(('b',BE),('a',AF)):
        ms=[]
        for n in names.split():
            fn=D+n+'.stl'
            if not os.path.exists(fn):continue
            if nm=='a' and os.path.exists(AL+n+'.stl'):fn=AL+n+'.stl'
            m=trimesh.load(fn);ms.append((t(np.asarray(m.vertices,float)),m.faces,R_.get(n,{'color':'#9a9a98'})['color']))
        out[nm]=ms
    if box is None:
        A=np.vstack([v for v,_,_ in out['a']]);A=A[A[:,2]>50];p=np.array(pp)+f*A[:,:2]/A[:,2:];lo=np.maximum(p.min(0)-25,0);hi=np.minimum(p.max(0)+25,(W,H));box=(*lo.astype(int),*hi.astype(int))
    box=tuple(int(x) for x in box);col=1 if (box[2]-box[0])>3.5*(box[3]-box[1]) else 2;s=scale or min(2.2,(2000 if col==1 else 1000)/max(box[2]-box[0],box[3]-box[1]));L=[]
    p=None
    for nm in('b','a'):
        I,Z=shot(out[nm],box,s,f,pp=pp)
        if p is None:p=im.crop(box).resize((I.shape[1],I.shape[0]),3).point(lambda q:min(255,int(255*(q/255)**g)))
        E=np.array(p);e=binary_dilation(edge(I,Z));E[e]=(255,70,40) if nm=='b' else (0,235,255);L.append((Image.fromarray(E),I))
    P=[(p,'Photo'),(L[0][0],'Before (4.4): outlines of the old model'),(L[1][0],'After (4.5): outlines of the corrected model'),(Image.fromarray(L[1][1]),'Corrected model from the same camera')]
    w,h=p.size;F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20);o=Image.new('RGB',(w if col==1 else 2*w+8,(4*(h+38) if col==1 else 2*h+68)+34),'#16181b');d=ImageDraw.Draw(o);d.text((10,6),(title+'. Another car or engine, reference only. '+NOTE.get(k,'')),fill='white',font=F)
    for i,(q,c) in enumerate(P):
        x=0 if col==1 else (i%2)*(w+8);y=34+(i if col==1 else i//2)*(h+38);d.text((x+10,y+3),c,fill=('#ddd','#ff6a4a','#36e6ff','#ddd')[i],font=F);o.paste(q,(x,y+30))
    o.save(f'work/baf/{k}{tag}.png');print(k,box,round(s,2),o.size)
if __name__=='__main__':
    for v in VS:
        a=v.split('@');run(a[0],tuple(map(int,a[1].split(','))) if len(a)>1 else None)
