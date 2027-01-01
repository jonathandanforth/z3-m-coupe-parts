"""coolant tank top, filler cap, vent screw and the panel of the fan shroud around them, after the S52 photo and the scan (4.5)
python3 tank45.py [t top][c cap][v vent screw][p panel][h hose]   car coordinates"""
import sys;sys.path[:0]=['project/w/cad3/sheets','project/w/s2','work']
import numpy as np,trimesh,manifold3d as M,os
from sdfkit import *
D='project/w/d3_44/stl/';N='work/n45/'
CC=np.array((-295.5,-303.5));CZ=731.8;VS=np.array((-250.,-327.))
# outline of the tank's shoulder from above (scan), clockwise from the front left
R0=38.7;XR,YF,YR=-336.4,-347.8,-257.3                                              # collar: outer edge at the right side of the car, front and rear edge (two open-hood photos and the scan)
_a=np.linspace(np.pi*1.5,np.pi,14);O=[(XR+R0+R0*np.cos(t),YF+R0+R0*np.sin(t)) for t in _a]+[(XR+R0+R0*np.cos(t),YR-R0+R0*np.sin(t)) for t in np.linspace(np.pi,np.pi/2,14)]
O+=[(-282,-257.3),(-262,-257.9),(-243,-259.2),(-226,-262.6),(-211.5,-269.3),(-201.4,-280.5),(-196,-294.5),(-194.4,-314),(-194,-334),(-194.2,-343),(-198,-347)]
def smooth(p,n=3):
    p=np.array(p,float)
    for _ in range(n):q=np.roll(p,-1,0);p=np.stack([.75*p+.25*q,.25*p+.75*q],1).reshape(-1,2)
    return p
Os=smooth(O)
zp=lambda y:704.6+.055*(np.asarray(y)+312)                                 # upper face of the panel
# the scan puts tank and panel 14 mm lower than the straight top of the radiator, the photo fits both; drawn half way, moved along the photo's line of sight
T=np.array((1.87,-3.7,8.))
def mv(t):t.apply_translation(T);return t
def lobe(x,y,r=0):
    """plate of the vent screw: two circles run into one, up to the filler neck"""
    a=np.hypot(x+250.,y+327.)-17.;b=np.hypot(x+256.2,y+313.)-17.6;return smin(a,b,6.)-r
def pr(n,t):print(n,t.is_watertight,round(t.volume/1e3,1),t.bounds.round(1).tolist())
def top(h=.6):
    P,lo,n=grid((-339.5,-354,645),(-190,-254.5,712.5),h);x,y,z=P[...,0],P[...,1],P[...,2]
    d=-inpoly(x[...,0],y[...,0],Os)[...,None]*np.ones_like(z)                # distance in from the outline
    x2,y2=x[...,:1],y[...,:1];s=lambda a,b,t:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(b-a),0,1))
    # upper face: high dome behind the step, lower around the neck and in front, lowest at the left front corner
    H=709.6-1.6*np.square(np.clip((x2+225)/42,-1.2,1.2));left=s(-262,-282,x2);H=H*(1-left)+left*(703.2-7.*s(-318,-348,y2))
    front=np.minimum(709.,697.2);fr=(y2<-307.2)&(x2>-300.6);H=np.where(fr,697.,H)
    dr=12.;r=9.+9.*left;d1=d-dr;t=np.clip(d1,0,r);dz=r-np.sqrt(np.maximum(r*r-(r-t)**2,0));Z=H-dz*.95
    wall=-(d-dr+.035*(z-669.));out=np.maximum(wall,(z-Z)*.75);out=smax(out,648.-z,.5)
    # collar all round: flat rim with two grooves, thinner toward the edge underneath
    ZC=669.4;st=ZC+.7*s(4.6,5.2,d)-.75*np.clip(1-np.abs(d-4.6)/.75,0,1)-.75*np.clip(1-np.abs(d-9.6)/.75,0,1);col=smax(-d,np.maximum((z-st)*.9,ZC-9.6-z),1.2);col=np.maximum(col,d-16);out=smin(out,col,1.2)
    out=np.minimum(out,np.maximum(lobe(x,y,9.),np.maximum(z-(zp(y)-3.4),-z+zp(y)-6.)))
    L=lobe(x,y);bs=np.maximum(L,np.maximum(z-(zp(y)+.7),680.-z));bs=smax(bs,L+0.,.1);out=np.minimum(out,bs)
    # recess of the vent screw with a ring, and two tabs
    rv=np.hypot(x-VS[0],y-VS[1]);zz=zp(VS[1])+.7
    out=smax(out,-np.maximum(rv-10.,zz-2.2-z),.4)
    # raised half ring with the word ENTLUEFTEN, a shallow window at one end and an open slot at the other
    x1,y1=x[:,:,0]-VS[0],y[:,:,0]-VS[1];hr=np.maximum(np.maximum(rv-16.4,10.4-rv),y-VS[1]-3.4);out=smin(out,np.maximum(hr,np.maximum(z-zz-.8,zz-1.-z)),.25)
    TT=text_ring(x[:,:,0],y[:,:,0],[('ENTLÜFTEN',-np.pi/2,False)],13.4,3.4,*VS)
    from scipy.ndimage import distance_transform_edt as edt
    sd=np.where(TT,-edt(TT),edt(~TT))*h;sd=np.clip(sd+.5*h*np.where(TT,1,-1),-3,3)[...,None];out=np.minimum(out,np.maximum(sd,np.maximum(z-zz-1.15,zz-z)))
    win=np.maximum(np.maximum(abs(x-VS[0]-13.4)-2.2,abs(y-VS[1]-1.)-3.4),zz+.1-z);out=np.maximum(out,-win);slot=np.maximum(np.maximum(abs(x-VS[0]+13.6)-2.4,abs(y-VS[1]-1.)-2.2),zz-1.8-z);out=np.maximum(out,-slot)
    # filler neck
    rc=np.hypot(x-CC[0],y-CC[1]);out=smin(out,np.maximum(rc-28.6,np.maximum(z-711.8,690.-z)),2.)
    # inside
    ins_=np.maximum(wall+2.4,z-(Z-2.6));ins_=np.maximum(ins_,-(lobe(x,y,0)+0)*0-1e3);solid=np.maximum(rv-7.6,0*z-1e3);ins_=smax(ins_,-(rv-7.),.6);ins_=np.where(z<653.9,ins_,ins_)
    neckin=rc-25.;ins2=np.minimum(ins_,np.maximum(neckin,690-z));f=np.maximum(out,-ins2);f=np.maximum(f,-(rv-4.7))
    t=polish(mesh(f,lo,h,n),f,lo,h,n);g=man(t)
    # the neck goes on above the grid with its screw thread; nipple of the vent hose low at the front, under the panel
    nk=M.Manifold.cylinder(18,26,26,128).translate((CC[0],CC[1],708.))-M.Manifold.cylinder(30,20.6,20.6,128).translate((CC[0],CC[1],700.));g=g+nk
    a=np.linspace(0,2*np.pi*2.4,220);w=np.clip(np.minimum(a,a[-1]-a)/.8,0,1);V=[];F=[]
    for i,(q,k) in enumerate(zip(a,w)):
        c,s_=np.cos(q),np.sin(q);zc=713.+4.2*q/(2*np.pi)
        for rr,dzc in((25.6,-1.5),(26.+1.5*k,-.4),(26.+1.5*k,.5),(25.6,1.5)):V.append((CC[0]+rr*c,CC[1]+rr*s_,zc+dzc))
        if i:
            b=4*i
            for j in range(4):k0,k1=b-4+j,b-4+(j+1)%4;F+=[(k0,k0+4,k1),(k1,k0+4,k1+4)]
    e=4*(len(a)-1);F+=[(0,1,2),(0,2,3),(e,e+2,e+1),(e,e+3,e+2)];th=trimesh.Trimesh(V,F);th.fix_normals();th=th if th.volume>0 else (th.invert() or th);g=g+man(th)
    nz=M.Manifold.cylinder(16,4.1,4.1,64).translate((-225.5,-353.9,676.))+M.Manifold.sphere(4.1,64).translate((-225.5,-353.9,692.))+M.Manifold.cylinder(14,4.1,4.1,64).rotate((-90,0,0)).translate((-225.5,-353.9,692.));bo=M.Manifold.cylinder(30,2.,2.,32).translate((-225.5,-353.9,670.))
    g=man(mv(unman(g)))+nz-bo;t=big(unman(g));pr('expansion-tank-top',t);save(t,'expansion-tank-top',17500,fine=30000);return t
def text_ring(rx,ry,words,r0,hgt,cx,cy,res=.12):
    """raised letters round a circle, as a height mask on polar coordinates"""
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',60);k=60*.73;out=np.zeros(rx.shape,bool);th=np.arctan2(ry-cy,rx-cx);rr=np.hypot(rx-cx,ry-cy)
    for w,mid,up in words:
        b=f.getbbox(w);W,Hh=b[2]+4,80;im=Image.new('L',(W,Hh),0);ImageDraw.Draw(im).text((2,4),w,font=f,fill=255);a=np.asarray(im)>128;mm=hgt/k
        u=((mid-th+np.pi)%(2*np.pi)-np.pi)*r0/mm*(1 if up else -1)+W/2;v=(4+58)-(rr-r0+(hgt/2))/mm if up else (4+58)+(rr-r0-hgt/2)/mm
        i=np.round(u).astype(int);j=np.round(v).astype(int);ok=(i>=0)&(i<W)&(j>=0)&(j<Hh);z=np.zeros(rx.shape,bool);z[ok]=a[j[ok],i[ok]];out|=z
    return out
def cap(h=.42):
    P,lo,n=grid((-335,-343,707.5),(-256,-264,735),h);x,y,z=P[...,0]-CC[0],P[...,1]-CC[1],P[...,2];r=np.hypot(x,y);a=np.degrees(np.arctan2(y,x))
    q=((a+17.)%90)/90;q=1-q                                                    # four grips: the wall swells in the turning direction and steps back
    q=np.clip(q,0,1);sw=np.where(q>.985,(1-q)/.015,q/.985);rl=31.2+3.3*np.clip((sw-.15)/.85,0,1)**1.4
    low=np.clip((CZ-1.5-z)/12.,0,1);wall=31.6+(rl-31.2)*(.25+.75*low)
    f=smax((r-wall)*.93,np.maximum(z-CZ,710.4-z),1.6)
    rim=np.maximum(r-(rl+.7),np.maximum(z-713.2,710.4-z));f=smin(f,rim*.93,.8)
    f=np.minimum(f,np.hypot(r,z-CZ+.6)-1.3)                                    # center pip
    T=text_ring(P[:,:,0,0],P[:,:,0,1],[('NICHT HEISS ÖFFNEN',np.radians(82),True),('DO NOT OPEN HOT',np.radians(-41),True),('NE PAS OUVRIR CHAUD',np.radians(-160),True)],24.2,3.9,*CC)
    from scipy.ndimage import distance_transform_edt as edt
    sd=np.where(T,-edt(T),edt(~T))*h;sd=np.clip(sd+(.5*h)*np.where(T,1,-1),-3,3)[...,None];f=np.minimum(f,np.maximum(sd,np.maximum(z-CZ-.5,CZ-1.-z)))
    f=np.maximum(f,-np.maximum(r-28.,z-(CZ-3.2)));pg=np.maximum(r-20.2,(CZ-3.6)-z-3);f=np.minimum(f,np.maximum(np.maximum(r-20.,716.-z),z-CZ+3.));f=np.maximum(f,-np.maximum(r-17.4,z-CZ+5.4))
    t=polish(mesh(f,lo,h,n),f,lo,h,n);t=mv(t);pr('expansion-tank-cap',t);save(t,'expansion-tank-cap',17500,fine=44000)
def vent(h=.22):
    """black plastic screw with a cross recess, as in the open-hood photos"""
    z0=float(zp(VS[1])+.7);P,lo,n=grid((-261,-338,z0-14.5),(-239,-316,z0+4),h);x,y,z=P[...,0]-VS[0],P[...,1]-VS[1],P[...,2]-z0;r=np.hypot(x,y);c,s_=np.cos(np.radians(8)),np.sin(np.radians(8));u=x*c+y*s_;v=-x*s_+y*c
    f=smax(r-9.6,np.maximum(z-1.6,-2.-z),.5);f=smin(f,np.maximum(r-4.4,np.maximum(z-0,-13.-z)),.3)
    f=smax(f,-np.maximum(np.minimum(abs(u),abs(v))-1.,np.maximum(r-8.2,-.6-z)),.25)                           # cross slot
    f=np.maximum(f,-np.maximum(np.maximum(r-7.9,1.05-z),2.1-np.minimum(abs(u),abs(v))))                         # sunk sectors with a rim beside the slots
    for k in range(3):f=np.minimum(f,np.maximum(abs(r-4.6)-.35,abs(z+4.+2.6*k)-.55))
    t=polish(mesh(f,lo,h,n),f,lo,h,n);t=mv(t);pr('expansion-tank-vent-screw',t);save(t,'expansion-tank-vent-screw',12000,fine=16000)
def body():
    """light lower half: section under the collar, flared toward the engine at the top (widths by height from draft 4.2, 14.5 mm taller)"""
    from scipy.interpolate import PchipInterpolator as PC
    SEC=[(470,-250,.24),(500,-248,.25),(535,-243.5,.3),(562,-236,.42),(588,-224.5,.6),(615,-211,.8),(636,-203,.93),(652,-199.5,1.)];up=lambda z:z+max(0.,min(1.,(z-584.)/68.4))*14.5
    zs=[up(q[0]) for q in SEC];xr=PC(zs,[q[1] for q in SEC]);kk=PC(zs,[.86*q[2] for q in SEC]);RR=[25,25,16,14,14,16]
    def sec(z,d):
        z_=min(max(z,470.),up(652.));k=float(kk(z_));x1=float(xr(z_));P=np.array([(-323.4,-272.),(-323.4,-340.5),(x1-39*k,-340.5),(x1,-340.5+36*k),(x1,-272-40*k),(x1-52*k,-272.)]);o=[]
        n=len(P);un=lambda v:v/np.linalg.norm(v)
        L=[un(P[(i+1)%n]-P[i]) for i in range(n)];N=[np.array((l[1],-l[0])) for l in L];c=P.mean(0);N=[m if (c-P[i])@m>0 else -m for i,m in enumerate(N)];Q=[]
        for i in range(n):
            A=np.array([N[i-1],N[i]]);Q.append(np.linalg.solve(A,[N[i-1]@(P[i-1])+d,N[i]@P[i]+d]))
        for i in range(n):
            p,q,r=Q[i-1],Q[i],Q[(i+1)%n];u,v=un(p-q),un(r-q);g=np.arccos(np.clip(u@v,-1,1));R=max(2.,RR[i]-d);t=min(R/np.tan(g/2),.47*np.linalg.norm(p-q),.47*np.linalg.norm(r-q));R=t*np.tan(g/2);O_=q+un(u+v)*R/np.sin(g/2);a0=np.arctan2(*(q+u*t-O_)[::-1]);a1=np.arctan2(*(q+v*t-O_)[::-1]);da=(a1-a0+np.pi)%(2*np.pi)-np.pi
            for w in np.linspace(0,1,17):o.append((O_[0]+R*np.cos(a0+da*w),O_[1]+R*np.sin(a0+da*w),z))
        return np.array(o)
    def loft(S):
        m=len(S[0]);V=np.vstack(S+[S[0].mean(0)[None],S[-1].mean(0)[None]]);F=[]
        for i in range(len(S)-1):
            for j in range(m):a,b,c,e=i*m+j,i*m+(j+1)%m,(i+1)*m+j,(i+1)*m+(j+1)%m;F+=[(a,b,e),(a,e,c)]
        n=len(S)*m
        for j in range(m):F+=[(n,(j+1)%m,j),(n+1,(len(S)-1)*m+j,(len(S)-1)*m+(j+1)%m)]
        t=trimesh.Trimesh(V,F);t.fix_normals();t=t if t.volume>0 else (t.invert() or t);return man(t)
    z1=up(652.4)+4.;fr=lambda z:5.*(1-np.sqrt(max(0.,1-min(1.,max(0.,(475.-z)/5.))**2)))                     # rounded foot
    Z=[470,470.6,471.6,473,475]+list(np.linspace(480,z1,46));g=loft([sec(z,fr(z)) for z in Z]);i=loft([sec(z,2.6+(0 if z>478 else fr(z-3)))for z in [473,474,475.5,478]+list(np.linspace(482,z1+3,46))])
    cy=lambda c,z0,z2,r,r2=None,n=96:M.Manifold.cylinder(z2-z0,r,r2 or r,n).translate((*c,z0))
    NK=(-296.,-284.4);HX=(-307.,-321.);nk=cy(NK,441,472,11.6)
    for k in range(4):z=471-7-k*5.4;nk=nk+cy(NK,z-1.6,z+.4,12.6)
    nk=nk+M.Manifold.cube((32,2.4,10),True).translate((*NK,467))+M.Manifold.cube((2.4,30,10),True).translate((*NK,467));hx=cy(HX,467,472,11.4)+cy(HX,450,468,10.4)
    g=g+nk+hx-i-cy(NK,430,480,8.8)-cy(HX,440,480,7.6)
    for q0,q1 in(((-328,-354,654),(-313.8,-338.6,682)),((-315,-354,654),(-310,-341.8,682))):g=g-M.Manifold.cube(tuple(np.subtract(q1,q0))).translate(q0)
    t=unman(g);pr('expansion-tank',t);t=big(t);save(t,'expansion-tank',19000,fine=24000)
def panel(h=.55):
    """panel of the shroud round the vent screw, reaching to the dome of the tank and under the filler cap; corner bracket at the left"""
    f0=N+'raw/fan-shroud-before-tank.stl'
    if not os.path.exists(f0):trimesh.load(N+'fine/fan-shroud.stl').export(f0)
    S=man(trimesh.load(f0));P,lo,n=grid((-322,-376,676),(-160,-300,722),h);x,y,z=P[...,0],P[...,1],P[...,2]
    A=[(-300.6,-350.6),(-300.6,-326),(-280,-307.6),(-209.2,-307.6),(-207.6,-309.2),(-207.4,-325.5),(-204.2,-329),(-166,-331.6),(-166,-365.2),(-281.6,-364.4),(-281.6,-350.6)]
    e=inpoly(x[...,0],y[...,0],A)[...,None];rc=np.hypot(x-CC[0],y-CC[1]);L=lobe(x,y,.8)
    e=np.maximum(np.maximum(e,-L),30.2-rc);w=np.clip((x+232.)/54.,0,1);w=w*w*(3-2*w);t0=zp(y)*(1-w)+(718.3-8.)*w;f=smax(e,np.maximum(z-t0,t0-2.6-z),.5)
    lip=np.maximum(np.maximum(abs(y+308.3)-.9,np.maximum(-240.-x,x+208.5)),np.maximum(z-t0-1.4,t0-2-z));f=smin(f,np.maximum(lip,-L),.5)              # bright edge beside the dome
    rib=np.maximum(abs(x+226.4+(y+345)*-.12)-.6,np.maximum(z-t0-.35,t0-1-z));f=np.minimum(f,np.maximum(rib,np.maximum(-365-y,y+318)))                  # fine moulded line
    # corner bracket: bar over the radiator's end and a small open box
    bar=smax(np.maximum(np.maximum(-321.-x,x+281.),np.maximum(-352.8-y,y+347.2)),np.maximum(z-706.,697.-z),.6);bx=np.maximum(np.maximum(-322.4-x,x+300.4),np.maximum(-372.-y,y+348.));bx=np.maximum(bx,np.maximum(z-703.4,680.-z));bi=np.maximum(np.maximum(-320.-x,x+302.8),np.maximum(-369.6-y,y+360.));bi=np.maximum(bi,683.-z)
    f=np.minimum(f,np.minimum(bar,np.maximum(bx,-bi)))
    a=big(polish(mesh(f,lo,h,n),f,lo,h,n),4);a=mv(a);pr('panel',a);S=S-M.Manifold.cube((92.,47.,30.)).translate((-266.,-372.5,701.))
    # room for the tank under the panel stays free
    k=S+man(a);tk=man(trimesh.load(N+'fine/expansion-tank-top.stl'));k=k-tk
    for q in('radiator','radiator-end-tank-right','radiator-foam'):
        if os.path.exists(D+q+'.stl'):k=k-man(trimesh.load(D+q+'.stl'))
    t=big(unman(k));pr('fan-shroud',t);save(t,'fan-shroud',17500,fine=52000)
def hose():
    S=man(trimesh.load(D+'expansion-tank-hose.stl'))-M.Manifold.cube((60,60,60)).translate((-260.,-372.,682.));t=big(unman(S));pr('hose',t)
    for k in('','fine/'):t.export(N+k+'expansion-tank-hose.stl')
    C=sorted(trimesh.load(D+'expansion-tank-hose-clamps.stl').split(),key=lambda q:-q.centroid[2]);C.sort(key=lambda q:-q.bounds[1][2]);print([q.bounds.round(0).tolist() for q in C][:4])
    hi=[q for q in C if q.centroid[2]>650];lo=[q for q in C if q.centroid[2]<=650];h=trimesh.util.concatenate(hi);c=np.array((-241.7,-340.9,708.3));a=trimesh.geometry.align_vectors((7.5,-8.4,4.8)/np.linalg.norm((7.5,-8.4,4.8)),(0,0,-1.));h.apply_translation(-c);h.apply_transform(a);h.apply_translation((-225.5,-353.7,678.5));o=trimesh.util.concatenate([h]+lo)
    for k in('','fine/'):o.export(N+k+'expansion-tank-hose-clamps.stl')
    print('clamps',o.is_watertight,h.bounds.round(1).tolist())
    m=trimesh.load(D+'expansion-tank-clip-cap.stl');m.apply_translation((26.5,0,-30.))
    for k in('','fine/'):m.export(N+k+'expansion-tank-clip-cap.stl')
if __name__=='__main__':
    w=sys.argv[1] if len(sys.argv)>1 else 'tv'
    if 't' in w:top()
    if 'c' in w:cap()
    if 'v' in w:vent()
    if 'b' in w:body()
    if 'p' in w:panel()
    if 'h' in w:hose()
