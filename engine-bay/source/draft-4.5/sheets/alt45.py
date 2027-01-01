"""alternator housing redrawn from the owner's close-up scan (radii read every 3 degrees), blended like a casting; local frame: axis along Y, rear +, zero = A0"""
import sys;sys.path[:0]=['project/w/cad3/sheets']
from sdfkit import *
import time
OLD=trimesh.load('project/w/cad3/out/alternator.stl',process=False).vertices;NEW=trimesh.load('project/w/d3_44/stl/alternator.stl',process=False).vertices
A0=np.array((222.,-145,499.6))
def rigid():
    a,b=np.asarray(OLD),np.asarray(NEW);ca,cb=a.mean(0),b.mean(0);u,s,v=np.linalg.svd((a-ca).T@(b-cb));Q=(v.T@np.diag((1,1,np.sign(np.linalg.det(v.T@u.T))))@u.T);t=cb-Q@ca;print('fit',np.abs((a@Q.T+t)-b).max().round(4));return Q,t
def place(m,Q=None):
    q,t=rigid();m=m.copy();m.vertices=(np.asarray(m.vertices)+A0)@q.T+t;return m
def housing(h=.6):
    P,lo,n=grid((-108,-78,-81),(81,26,81),h);x,y,z=P[...,0],P[...,1],P[...,2];del P
    r=np.hypot(x,z);t=np.degrees(np.arctan2(x,z));rd=np.pi/180
    arc=lambda t0:r*((t-t0+180)%360-180)*rd
    # housing, revolved
    PO=[(0,-71.5),(47.5,-71.5),(50,-70),(53.4,-67.8),(57.8,-65),(61.4,-61.2),(63.8,-56.6),(65.4,-51),(66.3,-45),(67.1,-37),(67.4,-31.4),(68.2,-30.8),(68.9,-14),(69,-7.4),(68.4,-5.6),(67.8,2),(67,15),(65.6,20.5),(63.6,23.6),(0,23.6)]
    PI=[(-9,-66.2),(47,-66.2),(53.5,-62),(58,-56.5),(60.4,-46),(61.4,-34),(58.7,-32.6),(58.7,-10),(62.2,-8.6),(62.2,17),(59.6,20.2),(-9,20.2)]
    body=inpoly(r,y,PO);inn=inpoly(r,y,PI)
    # raised pads: rear housing and middle ring
    box1=lambda t0,t1,y0,y1,e:smax(np.maximum(arc(t1),-arc(t0)) ,np.maximum(y0-y,y-y1),e)
    padprof=lambda R,y1:np.maximum(r-R+np.maximum(0,(y-12)*.10),(y-y1)+np.maximum(0,(r-70)*.45))
    for t0,t1 in((-25.8,-4.6),(65.4,85.2),(184,202)):
        a=smax(box1(t0,t1,-7,18.6,2.),padprof(75.8,18.6),1.6);a=np.maximum(a,54-r);body=smin(body,a,2.2)
        a=smax(box1(t0-1,t1+1.2,-31,-6,3.),r-75.5-.0,3.);a=np.maximum(a,54-r);body=smin(body,a,7.)
    # clip rib beside the second pad
    a=smax(np.hypot(arc(60.3),(r-70.4))-6.3,np.maximum(-31-y,y+2.2),1.2);body=smin(body,a,1.4)
    # bolt bosses on the front half
    for t0 in(-18.6,73.4,191.5):
        a=smax(np.hypot(arc(t0),(r-67.4))-(7.6+.02*(y+31)),np.maximum(-66.5-y+np.maximum(0,(r-64)*.55),y+30),1.5);body=smin(body,a,3.2)
    # hinge arm: flat top 76 mm off the axis, square to 20 degrees before the top
    hx,hz=-88.5,37.5;c,s=np.cos(20*rd),np.sin(20*rd);u=-x*s+z*c;w=-x*c-z*s                                    # u: up from the axis, w: out along the arm
    hu,hw=-hx*s+hz*c,-hx*c-hz*s
    low=inpoly(w,u,[(8,76),(40,76),(60,75.8),(hw+2,hu+12.6),(hw+9,hu+9),(hw+12.6,hu),(hw+9,hu-9),(hw,hu-12.6),(hw-8,hu-10),(hw-17,hu-1.5),(48,60.6),(30,60),(8,58)])
    e=np.clip((w-30)/(hw-6-30),0,1);front=-54.2-22*e**2.6;arm=smax(low,np.maximum(front-y,y+31.4),1.6)
    hub=smax(np.hypot(x-hx,z-hz)-12.8,np.maximum(-76-y,y+31.4),1.2);arm=smin(arm,hub,2.);body=smin(body,arm,4.)
    # parting ridge of the casting along the arm
    body=np.where((w>10)&(u>hu-30),body-.45*np.exp(-((y+46)/.7)**2)*np.clip((w-12)/8,0,1),body)
    # hollow
    f=smax(body,-inn,.6);del body,inn
    # front face: ring, spokes, hub
    face=np.maximum(np.maximum(r-47,20-r),np.abs(y+69)-5.);win=np.maximum(r-43.4,23.4-r)
    sp=np.full(r.shape,1e3,'f4')
    for a,wd in((-18,6.6),(28,1.9),(70,6.6),(115,1.9),(160,6.6),(206,1.9),(250,6.6),(297,1.9)):
        q=np.where(np.cos((t-a)*rd)>0,np.abs(arc(a)) if 0 else np.abs(r*np.sin((t-a)*rd)),1e3)-wd-np.clip((r-36)*.12,0,1.2);sp=np.minimum(sp,q)
    wn=smax(win,-sp,2.6);wn=np.maximum(wn,np.abs(y+69)-9);f=smax(f,-wn,.9);del wn,win,sp,face
    lip=smax(np.abs(r-46.6)-1.5,np.abs(y+71)-1.6,.8);f=smin(f,lip,.8)
    for a in(28,115,206,297):
        q=np.hypot(x-45.6*np.sin(a*rd),z-45.6*np.cos(a*rd));f=smin(f,smax(q-4.1,np.abs(y+69)-3.4,.8),1.2)
    b=smax(np.maximum(r-21.6,8.8-r),np.maximum(-74.5-y,y+60),1.1);f=smin(f,b,1.6)
    # cooling slots, front: along the side, over the shoulder, leaning as they run in to the ring
    FR=[5.5,15.8,26.3,36.6,46.7,56.6,95.5,106,116.5,127,137.5,148,158.5,169,206,216.5,227,237.5,248,258.5,269,279.5,290,300.5,-47.5,-37.6,-29.6]
    lean=9*np.clip((-49-y)/20,0,1)**2+4.*np.clip((60-r)/14,0,1)**2;sl=np.full(r.shape,1e3,'f4')
    for a in FR:
        q=np.abs(arc(a-lean))-np.clip(2.95-(58-r)*.03,2.4,2.95);sl=np.minimum(sl,q)
    gr=np.gradient(sl,h);gr=np.sqrt(gr[0]**2+gr[1]**2+gr[2]**2);sl=sl/np.clip(gr,1.,4.);del gr
    g=smax(sl,np.maximum(y+41.,49.6-r),2.3);g=np.maximum(g,48-r);
    g=np.maximum(g,.7-arm)                                                         # the arm stays whole
    f=smax(f,-g,1.1)
    RR=[5.4,16.5,26.6,36,45,54,95,105,115,125,135,145,155,165,175,210,220,230,240,250,260,270,280,290,300.5,310,319,328];sl=np.full(r.shape,1e3,'f4')
    for a in RR:sl=np.minimum(sl,np.abs(arc(a))-2.95)
    g=smax(sl,np.maximum(-5.6-y,y-20.6),2.3);g=np.maximum(g,54-r);f=smax(f,-g,1.1)
    # windows that show the clamp bolts, pockets of their heads
    for t0 in(-18,72.3,191.5):g=smax(np.abs(arc(t0))-6.4,np.abs(y+6.6)-5.3,1.);g=np.maximum(g,70.2-r);f=smax(f,-g,.5)
    for t0 in(-18.6,73.4,191.5):
        X,Zz=70.5*np.sin(t0*rd),70.5*np.cos(t0*rd);q=np.hypot(x-X,z-Zz);f=smax(f,-np.maximum(q-5.3,y+58.5),.6);f=np.maximum(f,-np.maximum(q-2.75,np.abs(y+25)-60))
    # joint between the two halves; hinge hole; bearing bore
    f=np.maximum(f,-np.maximum(np.abs(y+12.2)-.35,-(np.maximum(inpoly(r,y,PO),-1e3)+.7)))
    f=np.maximum(f,-(np.hypot(x-hx,z-hz)-5.6));f=np.maximum(f,-np.maximum(r-8.8,y+58))
    from scipy.ndimage import gaussian_filter
    return gaussian_filter(f,.42/h),lo,n
def clampbolts():
    import cadquery as cq
    sys.path.insert(0,'project/w/cad3')
    o=[]
    for a in(-18.6,73.4,191.5):
        X,Zz=70.5*np.sin(np.radians(a)),70.5*np.cos(np.radians(a));w=cq.Workplane('XZ',origin=(X,-58.3,Zz)).circle(2.45).extrude(-59)
        hd=cq.Workplane('XZ',origin=(X,-58.3,Zz)).circle(4.6).extrude(4.4).faces('<Y').edges().fillet(.9).faces('<Y').workplane().polygon(6,4.6).cutBlind(-2.6)
        nt=cq.Workplane('XZ',origin=(X,-9.6,Zz)).polygon(6,8.6).extrude(-6.2).edges('|Y').fillet(.3);o.append(w.union(hd).union(nt))
    return o
if __name__=='__main__' and sys.argv[1]=='bolts':
    import cadquery as cq
    from front45 import tight
    S=cq.Compound.makeCompound([w.val() for w in clampbolts()]);T=[]
    for nm,tol,ang in(('',.05,.25),('fine/',.03,.12)):
        cq.exporters.export(cq.Workplane(obj=S),'work/cb.stl',tolerance=tol,angularTolerance=ang);m=place(trimesh.load('work/cb.stl'));m.export('work/n45/'+nm+'alternator-clamp-bolts.stl');print(len(m.faces),m.is_watertight,m.body_count)
elif __name__=='__main__':
    T0=time.time();h=float(sys.argv[1]) if len(sys.argv)>1 else .6;f,lo,n=housing(h);print('field',round(time.time()-T0),f.shape,flush=True)
    m=big(mesh(f,lo,h,n));print(len(m.faces),m.is_watertight,m.bounds.round(1).tolist(),round(m.volume/1e3,1),round(time.time()-T0));m=place(m);m.export('work/alt_raw.stl');save(m,'alternator',19000,fine=110000);print(round(time.time()-T0))
