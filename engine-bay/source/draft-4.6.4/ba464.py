"""before and after, own renders only"""
import sys,os,json,numpy as np,pyvista as pv
from PIL import Image,ImageDraw,ImageFont
pv.OFF_SCREEN=True
A='work/before464/light/';B='project/w/d3/light/';R=json.load(open('work/R464.json'));CH=set(json.load(open('work/fit464.json')))|{'front-apron','front-apron-right','front-panel','panel-bolt','panel-bolt-front','panel-bolts-right','panel-clip-nuts'}
def bb(f):d=np.fromfile(f,dtype=np.uint8)[84:].reshape(-1,50)[:,12:48].copy().view('<f4').reshape(-1,3);return d.min(0),d.max(0)
BB={n:bb(B+n+'.stl') for n in R}
W,H=900,640
def shot(new,box,cam,ang,hide,full=()):
    b=np.array(box,float);P=pv.Plotter(off_screen=True,window_size=(W*2,H*2));P.set_background('#f4f4f2')
    for n,q in R.items():
        if any(n.startswith(h) for h in hide):continue
        f=(B if new or n not in CH else A)+n+'.stl'
        if not os.path.exists(f):continue
        l,h=BB[n];c=(l+h)/2
        if n not in CH and ((c>b[3:]).any() or (c<b[:3]).any()):continue
        if (l>b[3:]).any() or (h<b[:3]).any():continue
        m=pv.read(f).clean().compute_normals(split_vertices=True,feature_angle=32,consistent_normals=False)
        P.add_mesh(m,color=q['color'],smooth_shading=True,specular=.3,specular_power=18,ambient=.18)
    P.camera.position,P.camera.focal_point,P.camera.up=cam[0],cam[1],(0,0,1);P.camera.view_angle=ang;P.enable_anti_aliasing('ssaa')
    im=Image.fromarray(P.screenshot(None,return_img=True)).resize((W,H),Image.LANCZOS);P.close();return im
V=[('Left inner fender and its bolts, seen from the wheel side',(330,-460,420,760,190,830),((1500,-1150,1000),(600,-150,640)),22,['stock-','growl','headlight','low-','high','turn','aero','hood']),
('From above: wires rest on the metal, holes are round',(540,-345,560,720,140,800),((470,-420,1500),(630,-120,690)),21,['stock-','growl','headlight','strut-brace']),
('Right inner fender',(-720,-345,420,-330,190,830),((-60,-560,1350),(-560,-90,650)),27,['washer','right-headlight-h','headlight','strut-brace','secondary']),
('Right end of the front panel: the two bolts were missing',(-720,-620,560,-380,-180,760),((-900,-1150,1150),(-600,-320,650)),20,['washer','headlight','hood','aero'])]
if __name__=='__main__':
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22);S=Image.new('RGB',(W*2+30,(H+50)*len(V)+50),'#ffffff');d=ImageDraw.Draw(S);d.text((20,14),'Before (4.6.3)',font=F,fill='#222222');d.text((W+50,14),'After (4.6.4)',font=F,fill='#222222')
    for i,(t,box,cam,ang,hide) in enumerate(V):
        if len(sys.argv)>2 and str(i) not in sys.argv[2:]:continue
        y=50+i*(H+50)
        for j in(0,1):S.paste(shot(j,box,cam,ang,hide),(10+j*(W+10),y+38))
        d.text((20,y+6),t,font=F,fill='#222222')
    S.save(sys.argv[1],quality=88)
