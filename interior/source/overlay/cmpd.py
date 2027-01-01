# cmpc.py NAME x0 y0 x1 y1 [H] [hide,..]: crop of a photo beside the model from the same camera, and the model's outline on the crop. Camera window in the camera file's pixels
import sys; from scn import *
SKIN=('body:door','body:roof','body:windshield','body:quarter_glass','body:pillar_frame','body:sunroof','body:mirror','headliner','sun_visor','body:hood','body:fender','cluster_lens','dash:cluster_lens','gauge_lenses')
DOOR=lambda n,R:n.startswith(('door_','window_')) and not n.startswith(('door_sill','window_sw')) and (n.endswith(('_R','_right'))==R)
nm=sys.argv[1]; x0,y0,x1,y1=map(float,sys.argv[2:6]); H=int(sys.argv[6]) if len(sys.argv)>6 else 700; hide=sys.argv[7].split(',') if len(sys.argv)>7 and sys.argv[7] else ()
c=camload(f'o/{nm}_fit.npz'); src=open(f'o/{nm}.src').read().split()[0] if os.path.exists(f'o/{nm}.src') else f'{nm}.jpg'
im=Image.open(src).convert('RGB'); s=im.size[0]/c.W; k=H/(y1-y0); W=int((x1-x0)*k)
ph=np.array(im.crop((int(x0*s),int(y0*s),int(x1*s),int(y1*s))).resize((W,H),3))
d=Cam(c.rv,c.C,c.f*k,W,H,(c.cx-x0)*k,(c.cy-y0)*k,c.k1)
A=[a for a in cabin(extra_hide=tuple(hide)) if a[0].startswith(('door_','mirror_switch','window_switch')) and not a[0].endswith(('_R','_right')) and not a[0].startswith(('door_sill','mirror_switch_cap'))]
print(len(A))
S=Scene(A,lights='light kit'); a=S.rgb(d,1.); dp=S.depth(); i=S.ids(); a=np.clip((dist(a,d,1.)/255.)**.6*255,0,255).astype('uint8'); ln,_=lines(dp,i,d,1.); ln=dist(ln.astype(np.uint8),d,1.)>0
np.savez('o/_c.npz',dp=dist(np.nan_to_num(dp,nan=9e3).astype(np.float32),d,1.),ids=dist(i.astype(np.int32),d,1.),names=np.array([q[0] for q in S.a]))
o=np.hstack([ph,a,over(ph,ln)]); im=Image.fromarray(o); f=min(1,1990/im.size[0]); im.resize((int(im.size[0]*f),int(im.size[1]*f)),1).save(os.environ.get('OUT','cc_.jpg'),quality=90); print(im.size)
