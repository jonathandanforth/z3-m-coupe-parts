"""stock airbox 4.5: back half as one smooth moulding (front edge and horn measured on photo R), flat duct with crisp edges and rim"""
from sdfkit import *
from scipy.interpolate import PchipInterpolator as PC
from scipy.ndimage import gaussian_filter
D3='project/w/d3/stl/'
# section of the body at Y -230, x z ; the whole body climbs .04 towards the front
SEC=[(246.4,740),(248.5,751.3),(268,752.2),(303,740.2),(402,694.),(420,560),(326,566.5),(249.4,612.5),(246.8,640)]
FRX=[240,247.5,250,256,264,280,311,330,341.5,352,360.5,367.5,373,377.5,381,386,392,420];FRY=[-236,-250,-256,-262,-264.6,-265,-265.2,-266.4,-268.8,-273,-278.4,-285,-292.5,-301.5,-311.5,-326,-338,-338]
HY=[-345,-270,-240,-215,-195,-175,-150,-130,-112,-70];HX=[350,343,338,334,331.5,330.4,331,333,334.3,334];HZ=[590,638,660,676.8,688.3,697.3,705.5,709.5,711.3,711.3]
DY,DZ=(-221.7+-159.8)/2,723.6
def rrect(a,b,ha,hb,r):
    p=np.abs(a)-(ha-r);q=np.abs(b)-(hb-r);return np.minimum(np.maximum(p,q),0)+np.hypot(np.maximum(p,0),np.maximum(q,0))-r
def back(h=1.):
    lo=(218,-342,536);hi=(424,-72,768);G,lo,n=grid(lo,hi,h);x,y,z=G[...,0],G[...,1],G[...,2]
    zz=z+.04*(y+230);b=inpoly(x,zz,SEC);b=b.astype('f4')
    b=smax(b+4.5,0*b-99,1)-4.5 if False else b
    X=np.linspace(236,424,400);fy=PC(FRX,FRY)(X);D,T,S=poly2(x[:,:,0],y[:,:,0],np.c_[X,fy]);fr=np.where(y[:,:,0]>np.interp(x[:,:,0],X,fy),-D,D)[...,None]
    # the front face leans in towards the bottom, more so at the engine side
    low=np.clip((738-zz)/170,0,1);lean=low*(8+10*np.clip((330-x)/80,0,1));fr=fr+lean
    re=(y+111.5)+.22*np.clip(700-zz,0,200)*np.clip((420-x)/90,0,1)
    outer=smax(smax(b,fr,9.),re,9.);inner=smax(smax(b+3.,fr+3,7.),re+3,7.)
    # horn: tube on a curved line, crisp where it dives into the body
    cx=PC(HY,HX)(y[0,:,0]).astype('f4')[None,:,None];cz=PC(HY,HZ)(y[0,:,0]).astype('f4')[None,:,None];sl=np.gradient(cz[0,:,0],h);k=1/np.sqrt(1+sl**2);k=k[None,:,None].astype('f4')
    r=np.hypot(x-cx,(z-cz)*k);ho=np.maximum(r-48.6,np.maximum(-(y+221.5),y+76.5));hi_=np.maximum(r-45.4,-(y+216));ho=np.maximum(ho,612-zz)
    # rolled bead at the mouth and one ring behind it
    for yb,rr in((-79.2,1.7),(-93.5,.9),(-99.,.9)):ho=np.minimum(ho,np.hypot(r-48.6,y-yb)-rr) if yb>-90 else smin(ho,np.hypot(r-48.4,(y-yb))-rr*1.5,1.2)
    out=np.minimum(outer,np.maximum(ho,-(zz-600)));groove=np.abs(outer-0);out=smin(outer,ho,1.4)
    # lip along the upper front edge
    # duct collar: rim round the opening and the stub
    d=rrect(y-DY-.0,z-DZ+0*x,33.4,23.2,6);stub=np.maximum(rrect(y-DY,z-DZ,30.9,20.8,4.5),np.maximum(223-x,x-262));rim=smax(d,np.maximum(238.6-x,x-250),1.5);rim2=np.maximum(rim,-(rrect(y-DY,z-DZ,30,20,4)))
    out=smin(out,rim,2.);out=np.minimum(out,stub)
    hol=np.minimum(inner,np.maximum(hi_,np.where(y<-200,-1e3,-1e3)));hol=np.minimum(hol,np.maximum(rrect(y-DY,z-DZ,28.4,18.3,3),np.maximum(210-x,x-262)))
    # frame plane: everything ends at the filter; the old frame takes over from there
    fp=(x-404)*.8829-(z-712.)*.4695-(-0)*y;f=np.maximum(np.maximum(out,-hol),fp+3.)
    f=np.maximum(f,-np.maximum(np.maximum(hol,-fp-30),fp-1))
    f=np.clip(f,-5,5);f=gaussian_filter(f.astype('f4'),.4/h);m=mesh(f,lo,h,n);print('raw',len(m.faces),m.is_watertight);return polish(m,f,lo,h,n)
def halfspace(off):
    nrm=np.array([.8829,0,-.4695]);return nrm,float(np.array([404,0,712.])@nrm)+off
def frame():
    k=man(trimesh.load(D3+'stock-airbox-back-half.stl'));n,o=halfspace(-7.5);a,_=k.split_by_plane(tuple(n),o);return a
def duct():
    c=M.CrossSection.square((61.9-6,41.7-6),True).offset(3.,M.JoinType.Round,2,24)
    def tube(x0,x1,g=0,ch=0):
        q=c.offset(g,M.JoinType.Round,2,24) if g else c;return M.Manifold.extrude(q,x1-x0).transform(np.array([[0,0,1,x0],[1,0,0,DY],[0,1,0,DZ]],float))
    o=tube(121.5,234)
    # the mouth narrows a little, as in the photo
    for i in range(6):o=o+tube(116.6+i*.82,117.5+i*.82,-(4.6-i*.85))
    # seam flange along the lower front and rear edge
    fl=M.Manifold.cube((112,2.6,2.2)).translate((122,DY-30.95-2.2,DZ-20.85+3.2))+M.Manifold.cube((112,2.6,2.2)).translate((122,DY+30.95-.4,DZ-20.85+3.2))
    i=c.offset(-2.2,M.JoinType.Round,2,24);inn=M.Manifold.extrude(i,140).transform(np.array([[0,0,1,110],[1,0,0,DY],[0,1,0,DZ]],float))
    for j in range(6):pass
    mouth=c.offset(-5.6,M.JoinType.Round,2,24);inn2=M.Manifold.extrude(mouth,30).transform(np.array([[0,0,1,100],[1,0,0,DY],[0,1,0,DZ]],float))
    inn=M.Manifold.extrude(i,120).transform(np.array([[0,0,1,122],[1,0,0,DY],[0,1,0,DZ]],float));r=(o+fl)-inn-inn2
    sock=M.Manifold.extrude(c.offset(.25,M.JoinType.Round,2,24),40).transform(np.array([[0,0,1,222.6],[1,0,0,DY],[0,1,0,DZ]],float))
    return r-stubm()
def stubm():
    c=M.CrossSection.square((61.8-9,41.6-9),True).offset(4.7,M.JoinType.Round,2,24);return M.Manifold.extrude(c,60).transform(np.array([[0,0,1,222.8],[1,0,0,DY],[0,1,0,DZ]],float))
if __name__=='__main__':
    h=float(sys.argv[1]) if len(sys.argv)>1 else 1.
    m=back(h);m=decimate(m,120000);b=man(m)+frame();d=sorted(b.decompose(),key=lambda q:-q.volume());print('bodies',[round(q.volume()) for q in d][:5]);save(unman(d[0]),'stock-airbox-back-half',fine=52000,cap=18500)
    r=unman(duct());print('duct',r.is_watertight,len(r.faces),r.bounds.round(1).tolist());r.export('work/n45/stock-airbox-resonator.stl');r.export('work/n45/fine/stock-airbox-resonator.stl')
