s=open('project/dash/gbx/gbox.py').read()
def r(a,b):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r("b=g[1]*.72+g[2]*.28","b=g[1]*.9+g[2]*.1")
r("W=[]\nfor x in np.linspace(-576,-238.4,7)","""def st3(x):      # strip in space: upper edge, lower edge, direction toward the lid
    a,b,n=strip(x); t=np.r_[20,strip(x+10)[0]-strip(x-10)[0]]; v=np.cross(t,np.r_[0,b-a]); v/=np.linalg.norm(v); v=v if v[1]>0 else -v; return np.r_[x,a],np.r_[x,b],v,t/np.linalg.norm(t)
W=[]
for x in np.linspace(-576,-238.4,7)""")
r("a,b,n=strip(x); p=a*.55+b*.45; fr=fr-rod((x,*p),(0,*n),2.3,-5,10)","a,b,v,_=st3(x); fr=fr-rod(a*.55+b*.45,-v,2.3,-5,10)")
r("a,b,n=strip(x); B.append(dome((x,*(a*.6+b*.4)),(0,*-n),5.,ST-9.-.1))","a,b,v,_=st3(x); B.append(dome(a*.5+b*.5+v*.05,v,5.,ST-9.-.8))")
r("a,b,n=strip(XH); d=(b-a)/np.linalg.norm(b-a); CP=Plane(origin=(XH,*b),x_dir=(1,0,0),z_dir=(0,*-n)); up2=1 if np.dot(np.array(tuple(CP.y_dir)),np.r_[0,-d])>0 else -1","a,b,v,t=st3(XH); d=(b-a)/np.linalg.norm(b-a); CP=Plane(origin=tuple(b+v*.15),x_dir=tuple(t),z_dir=tuple(v)); up2=1 if np.dot(np.array(tuple(CP.y_dir)),-d)>0 else -1")
r("fr=fr-rod(tuple((CP.location*Pos(x,up2*8,0)).position),(0,*n),1.8,-3,8)","fr=fr-rod(tuple((CP.location*Pos(x,up2*8,0)).position),-v,1.8,-3,8)")
r("a,b,n=strip(x); p=np.r_[x,a*.55+b*.45]; m=np.r_[0,-n];","a,b,m,_=st3(x); p=a*.55+b*.45+m*.1;")
r("m=np.r_[0,-n]; q=rod(p,m,4.,0,.8)","m=st3(XH)[2]; q=rod(p,m,4.,0,.8)")
r("[(-49,Y(-31)),(49,Y(-31)),(42,Y(34)),(-42,Y(34))]","[(-53,Y(-32)),(53,Y(-32)),(49.5,Y(32)),(-49.5,Y(32))]")
r("[(-46.6,Y(-28.6)),(46.6,Y(-28.6)),(39.8,Y(31.6)),(-39.8,Y(31.6))]","[(-50.6,Y(-29.6)),(50.6,Y(-29.6)),(47.2,Y(29.8)),(-47.2,Y(29.8))]")
r("Pos(0,Y(31),-16.5)*Box(27,12,8)","Pos(0,Y(31),-17)*Box(28,14,9)")
r("(9,up2*-21,4.)","(9,up2*-21,3.4)"); r("(-9,up2*-21,4.)","(-9,up2*-21,3.4)")
r("(h[1]-r+10,h[2]+30),(h[1]-r,h[2]+24),fl,","(h[1]-r+10,h[2]+46),(h[1]-r,h[2]+40),fl,"); r("fl=(h[1]-r,h[2]+4)","fl=(h[1]-r,h[2]+20)")
r("(x,w,h[2]+2.8)","(x,w,h[2]+18.8)"); r("(x,w,h[2]+5.2)","(x,w,h[2]+21.2)")
r("(x,h[1]-r,h[2]+3),(x,h[1]-r+2.4,h[2]+3),(x,h[1]-r+2.4,h[2]+24),(x,h[1]-r,h[2]+24)","(x,h[1]-r,h[2]+19.5),(x,h[1]-r+2.4,h[2]+19.5),(x,h[1]-r+2.4,h[2]+40),(x,h[1]-r,h[2]+40)")
r("lid=lid-rod(ax(XA-15),U,3.3,0,400)","lid=lid-rod(ax(XA-15),U,3.3,0,400); lid=one(lid)-rod(ax(-573.),U,8.2,-6,3.2)-rod(ax(-241.8),U,8.2,-2.8,8)")
r("rod(ax(-577.6),U,7.2,0,5/U[0])","rod(ax(-577.6),U,7.2,0,4.6/U[0])")
r("fr=one(fr-rod(ax(XA-15),U,3.2,0,400)); ","fr=one(fr-rod(ax(XA-15),U,3.2,0,400)-bx(-600,-524,900,985,691.8,740))")
r("one(o),'28292b'","one(one(o)-rod(ax(-577.6),U,9.,-9,5)),'28292b'")
r("add('dash_lower_end','","e_=one(e_-rod(ax(-237.),U,9.,-5,9)); add('dash_lower_end','")
open('project/dash/gbx/gbox.py','w').write(s)
