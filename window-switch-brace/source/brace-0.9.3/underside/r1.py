from ren import *
PCK=(60,200,60)
from concurrent.futures import ProcessPoolExecutor
p=np.load('work/w/ov/sl6.npz')['p'];ng=15;K=['33414','33413','33405','33412'];sg={'33414':1,'33413':-1}
def loc(n,s):
    t=trimesh.load(X+n+'.stl');return t if s>0 else trimesh.Trimesh(t.vertices*[-1,1,1],t.faces[:,::-1],process=False)
def row(k):
    S=3;i=K.index(k);s=sg[k];c=scam(p[ng+9*i:ng+9+9*i],S);im=cv2.imread(f'work/photos/{k}.jpg');v=cv2.resize((255*(im/255.)**.55).astype(np.uint8),None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    x,y=pr(c,[[-s*1.5,4,-14]])[0][0];r=int(np.linalg.norm(pr(c,[[-s*1.5,37,-14]])[0][0]-[x,y])*1.3);y0=int(y-r);x0=int(x-r)
    v=cv2.copyMakeBorder(v,max(-y0,0),max(y0+2*r-v.shape[0],0),max(-x0,0),max(x0+2*r-v.shape[1],0),cv2.BORDER_CONSTANT,value=(255,255,255))
    q=v[max(y0,0):max(y0,0)+2*r,max(x0,0):max(x0,0)+2*r];f=1200/(2*r);q=cv2.resize(q,(1200,1200),interpolation=cv2.INTER_AREA);c=scam(c,1,x0,y0);c=scam(c,f);W=H=1200
    T=trimesh.load('work/w/ov/trim092.stl');T.apply_transform(np.linalg.inv(Gs(s)));Zt,_=zid(T,c,W,H)
    b=loc('v_brace',s)
    # glue: a bead along the brace's whole top edge, the cup round the screw post, the pocket round the rib
    from shapely.geometry import box as BX
    sec=trimesh.load(X+'v_brace.stl').section(plane_origin=[0,0,-3.75],plane_normal=[0,0,1]);T2,M=sec.to_2D();G=[]
    mir=lambda m:m if s>0 else trimesh.Trimesh(m.vertices*[-1,1,1],m.faces[:,::-1],process=False)
    for P in T2.polygons_full:
        m=trimesh.creation.extrude_polygon(P,1.2);m.apply_transform(M);m.apply_translation([0,0,-3.7-m.bounds[0][2]]);G.append((mir(m),GLU))
    m=trimesh.creation.cylinder(4.8,9.8,sections=90);m.apply_translation([-.25,32.5,-10.0]);G.append((mir(m),PCK))
    m=trimesh.creation.extrude_polygon(BX(-6,-31.1,-.5,-24.1),5.3);m.apply_translation([0,0,-7.9]);G.append((mir(m),PCK))
    g=cv2.addWeighted(shade(q,G,c,Zt),.66,q,.34,0)
    sw=[(loc('switch_right.body',s),BLK),(loc('switch_right.clips',s),MET),(loc('switch_right.base',s),YEL)]
    d=shade(q,[(b,ORG)],c,Zt);e=shade(q,[(b,ORG)]+sw,c,Zt)
    for n,a in zip('abcd',(q,g,d,e)): cv2.imwrite(f'p{k}{n}.png',a)
    return np.hstack([q,g,d,e])
if __name__=='__main__':
    with ProcessPoolExecutor(2) as ex: R=list(ex.map(row,('33414','33413')))
    hd=np.full((90,4800,3),40,np.uint8);p_=Image.fromarray(hd);d=ImageDraw.Draw(p_);f=ImageFont.truetype(FN,50)
    for i,t in enumerate(('Real photo, underside','Glue: blue on top edge, green in pockets','Brace in place','With the window switch in')): d.text((1200*i+24,18),t,font=f,fill=(255,255,255))
    def bar(t):
        q=Image.new('RGB',(4800,84),(70,70,70));ImageDraw.Draw(q).text((24,15),t,font=f,fill=(255,255,255));return np.array(q)
    o=np.vstack([np.array(p_),bar('Passenger side'),R[0],bar('Driver side'),R[1]])
    for i in(1,2,3): o[:90,1200*i-3:1200*i+3]=255;o[174:1374,1200*i-3:1200*i+3]=40;o[1458:,1200*i-3:1200*i+3]=40
    cv2.imwrite('r1.jpg',cv2.resize(o,None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA),[1,90]);print(o.shape)
