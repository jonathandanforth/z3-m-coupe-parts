"""loose cover photo beside the model from the solved camera: cwp.py n out box s [old]"""
import sys;sys.path[:0]=['work','project/w/s2']
from rcam import *
n,out,b,s=sys.argv[1:5];box=tuple(map(int,b.split(',')));s=float(s);old='old' in sys.argv
CC={'5':(1024,593.5),'0':(1756,596.5),'3':(1448.5,723.5)}[n];v=np.r_[np.load(f'cam{n}.npy')[:8],CC];v[7]=0
N='cowl-cover cowl-grille cowl-grille-right cowl-pattern-left cowl-pattern-right cowl-intake-rim-left cowl-intake-rim-right cowl-glass-lip wiper-hole-cap cowl-intake-screws cowl-seal'.split()
T=[]
for k in N:
    f='work/n45/fine/'+k+'.stl'
    if old or not os.path.exists(f):f=D+k+'.stl'
    if not os.path.exists(f) or (k=='cowl-seal'):continue
    T.append((pv.read(f),{'cowl-glass-lip':'#8a8a88','wiper-hole-cap':'#4a4c50'}.get(k,'#5c5e62'),k))
import rcam
P=pv.Plotter(off_screen=True,window_size=(int((box[2]-box[0])*s),int((box[3]-box[1])*s)),lighting='none')
for m,c,k in T:P.add_mesh(m,color=c,smooth_shading=True,split_sharp_edges=True,feature_angle=30,specular=.3,specular_power=15,ambient=.25,diffuse=.85)
for d,i in(((-900,900,2400),.8),((900,100,2000),.35)):P.add_light(pv.Light(position=d,focal_point=(0,600,800),intensity=i,light_type='scene light'))
P.set_background('#e8e4da');cam(P,0,0,v,box,s);I=P.screenshot(return_img=True)[...,:3].copy();P.close()
ph=Image.open(f'web/w{n}.png').convert('RGB').crop(box).resize((I.shape[1],I.shape[0]),3).point(lambda q:min(255,int(q*1.4)));o=Image.new('RGB',(I.shape[1],I.shape[0]*2+4));o.paste(ph,(0,0));o.paste(Image.fromarray(I),(0,I.shape[0]+4));o.save(out)
if 'ov' in sys.argv:
    from PIL import ImageFilter
    e=np.asarray(Image.fromarray(I).convert('L').filter(ImageFilter.FIND_EDGES)).astype(float);e[:2]=e[-2:]=0;e[:,:2]=e[:,-2:]=0;a=np.clip(e/45,0,1)[...,None];Image.fromarray((np.asarray(ph)*(1-a)+np.array((255,40,40))*a).astype('u1')).save(out[:-4]+'v.png')
