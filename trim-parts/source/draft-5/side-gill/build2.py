exec(open('build.py').read().split("pickle.dump")[0])
PT=d['pt']; PTS=['bf','br','u1o','u1i','u2o','u2i','u3o','u3i','l1i','l2i','l3i','l3o','l1o','l2o','TL','BL','TR','BR']; pt={k:PT[i] for i,k in enumerate(PTS)}
fuse=lambda a,*b:a.fuse(*b).clean() if 0 else a.fuse(*b)
def pos(s): return cq.Solid(s.wrapped.Reversed()) if s.Volume()<0 else s
import trimesh
from mtest import M as MM
def mv(q): m=MM(q,.08,.25); return m.volume if m.is_watertight else -1
def one(s):
    v=sorted(s.Solids(),key=lambda q:-q.Volume()); 
    if len(v)>1: say('  pieces',[round(q.Volume(),1) for q in v][:6])
    return v[0]
def loftrect(rows):
    "rows: y, x0, x1, z0, z1"
    return pos(cq.Solid.makeLoft([cq.Wire.makePolygon([V(a,y,c),V(b,y,c),V(b,y,e),V(a,y,e)],close=True) for y,a,b,c,e in rows],False))
# ---------- land and rail under the bar (inside face of the shell outward)
Z=lambda y:float(pz(N(y))); h1,h2=4.9,9.6
rl=loftrect([(y,Bx(y,Z(y))-.3,barsec(y)[4]+.6,Z(y)-h1,Z(y)+h1) for y in(399,410,425,450,490,540,590,633)])
ld=loftrect([(y,min(Bx(y,Z(y)),barsec(y)[4]-.8)-2.0,min(Fx(y,Z(y)+h_) for h_ in(-h2,0,h2))-1.0,Z(y)-h2,Z(y)+h2) for y in(630,650,680,710,742)]); 
def endland(ys):
    rows=[]
    for y in ys:
        W_=float(pw(N(y)))+1.9; lo=barsec(min(max(y,Y0+.05),Y1-.05))[4]; h3=(-W_,0,W_); x0=lo-1.75; rows.append((y,x0,max(Fx(y,Z(y)+h_) for h_ in h3)+1,Z(y)-W_,Z(y)+W_))
    W=[pos(cq.Solid.makeLoft([cq.Wire.makePolygon([V(p,y,c),V(q,y,c),V(q,y,e),V(p,y,e)],close=True) for y,p,q,c,e in rows],True))]
    return one(W[0].intersect(slab(d['F']-1.,d['F']-60)[0]))
lf=endland([363,370,380,388,393,397,401,405,410,416,422]); lr=endland([739,755,770,785,802.5]); say('end lands',lf.isValid(),lr.isValid()); say('land',rl.isValid(),ld.isValid())
# ---------- return flanges: the top edge 9.6 deep from behind the nose corner to y 790, the lower edge 1.6
T_=T[(T[:,0]<790)]; i0=int(np.argmax(T_[:,1]>693)); top=T[:len(T)]; 
def inset(P,t): g=np.gradient(P,axis=0); g/=np.linalg.norm(g,axis=1)[:,None]; n=np.c_[-g[:,1],g[:,0]]; return P+n*t
# T runs from the rear top corner forward and round the nose down to the lower front corner
c=np.array([565,657.]); s_=1 if np.linalg.norm(inset(T,2)[60]-c)<np.linalg.norm(T[60]-c) else -1
seg=T[(np.arange(len(T))>=int(np.argmin(abs(T[:,0]-790)+(T[:,1]<680)*99)))&((T[:,1]>688)|(T[:,0]>400))]; seg=pick(seg,24)
tp=inset(seg,s_*2.2); Lp=L[(L[:,0]>378)&(L[:,0]<812)]; lp=inset(pick(Lp,8),2.2); lp=lp if lp[:,1].mean()>Lp[:,1].mean() else inset(pick(Lp,8),-2.2)
tp=tp[np.argsort(-tp[:,0])] if tp[0,0]>tp[-1,0] else tp[::-1]; k_=int(np.argmin(tp[:,0])); tp=tp[:k_+1] if k_<len(tp)-1 else tp; lp=lp[np.argsort(lp[:,0])]
INS=outline([tp,[tp[-1],(296,tp[-1][1]-1)],[(296,tp[-1][1]-1),(296,lp[0][1])],[(296,lp[0][1]),lp[0]],lp,[lp[-1],(840,lp[-1][1])],[(840,lp[-1][1]),(840,730)],[(840,730),(tp[0][0],730)],[(tp[0][0],730),tp[0]]],690,870)
Sl=lambda a,b_:slab(a,b_)[0]
Yg=np.repeat(GY[:,None],len(GZ),1); t_=np.clip((Yg-306)/40,0,1); dep=3.0+6.6*t_*t_*(3-2*t_)
thick=Sl(d['F'],d['F']-dep).intersect(prism); thick=one(thick.cut(INS.intersect(Sl(d['B'],d['F']-60)))); low=one(box(690,870,290,840,590,645).cut(INS)); skin=one(thick.cut(low.intersect(Sl(d['F']-3.6,d['F']-60)))); say('skin with flanges',skin.isValid(),round(skin.Volume()))
# ---------- six clip posts: top plate with a slot open toward the middle of the gill, two side walls, one back wall on the edge side
posts=[('U1',364.1,26.),('U2',628.9,11.),('U3',768.8,26.6),('L1',419.1,26.),('L2',584.1,21.3),('L3',757.1,23.7)]; PW,PD,tw=18.,13.,2.2
def post(k,y,h):
    up=k[0]=='U'; E=T[T[:,1]>690] if up else L; E=E[np.argsort(E[:,0])]; ze=float(np.interp(y,E[:,0],E[:,1])); sg=-1 if up else 1; xe=Fx(y,ze)-h; zo=ze+sg*1.1; zi=zo+sg*PD
    lo,hi=min(zo,zi),max(zo,zi); mx=max(Fx(yy_,zz_) for yy_ in(y-PW/2,y+PW/2) for zz_ in(lo,hi))-1.3
    # the plate and two end walls are open toward the gill's edge; the wall on the middle side flares into the shell
    o=box(xe,mx,y-PW/2,y+PW/2,lo,hi); zw=zi-sg*tw; cav=box(xe+tw,mx+30,y-PW/2+tw,y+PW/2-tw,min(zo-sg*9,zw),max(zo-sg*9,zw))
    H_=max(6.,mx-xe-tw); fx=[xe+tw*.5,xe+tw+.35*H_,xe+tw+.7*H_,mx+2]; fw=[PW/2,PW/2+.4,PW/2+1.6,PW/2+4.]; fz=[0,.3,1.2,3.]
    web=cq.Solid.makeLoft([cq.Wire.makePolygon([V(X_,y-w_,zi-sg*tw),V(X_,y+w_,zi-sg*tw),V(X_,y+w_,zi+sg*f_),V(X_,y-w_,zi+sg*f_)],close=True) for X_,w_,f_ in zip(fx,fw,fz)],False)
    web=pos(web); zs=zo+sg*6.2; e_={'U1':-1,'U2':1,'L1':-1,'L2':1}.get(k,0); r_=2.3
    cyl=lambda Y_:cq.Solid.makeCylinder(r_,tw+2,V(xe-1,Y_,zs),V(1,0,0))
    if e_: ya,yb=sorted((y-e_*3.5,y+e_*(PW/2+1))); sl=box(xe-1,xe+tw+1,ya,yb,zs-r_,zs+r_).fuse(cyl(y-e_*3.5))
    else: sl=box(xe-1,xe+tw+1,y-2,y+2,zs-r_,zs+r_).fuse(cyl(y-2),cyl(y+2))
    return k,o.cut(cav).fuse(web).cut(sl),(xe,y,zs,sg)
inner=Sl(d['F']-1.2,d['F']-70); body=skin; ps=[post(*p) for p in posts]; RL=rl.intersect(Sl(np.full_like(d['F'],900.),d['B']-0.2))
def tryadd(b,mk,name):
    v0=mv(b)
    for k_,n in enumerate([0,.13,-.17,.31,-.29,.47]):
        q=mk(n); vq=mv(q); r=b.fuse(q,tol=1e-3 if k_%2 else None)
        if not r.Solids(): continue
        r=one(r); v1=mv(r); ok=r.isValid() and v0+vq*.1<v1<v0+vq+400; say('  +',name,k_,round(v1-v0),'of',round(vq),ok)
        if ok: return r
    raise SystemExit(name)
PQ=[one(p[1].intersect(inner)) for p in ps]; v0=mv(body); r=one(body.fuse(*PQ)); v1=mv(r); say('posts on',r.isValid(),round(v1-v0),'of',round(sum(mv(q) for q in PQ))); body=r
r=one(body.fuse(RL,ld)); body=r; r=one(tryadd(body,lambda e:lf.moved(cq.Location(V(0,e,0))),'front land')); r=one(tryadd(r,lambda e:lr.moved(cq.Location(V(0,e,0))),'rear land')); v2=mv(r); say('rail on',r.isValid(),round(v2-v1)); body=r
say('body 1',body.isValid(),round(body.Volume()))
# ---------- cuts: bar groove, tab slots, badge pocket
MAIN=[(434,457),(460.5,490),(517.5,555),(584,610),(613,672.5),(718.5,741.5)]
ta=lambda a,b,g,o_=0:loftrect([(y,Bx(y,Z(y))-14,barsec(y)[4]+1.2,Z(y)+o_-1.2-g,Z(y)+o_+1.2+g) for y in(a-g,(a+b)/2,b+g)])
SUB=[(447.5,457,9.5),(527,536,9.5),(600,607,9),(475.7,484.7,-8.5),(545.5,553.5,-8.5),(614.6,620.6,-8.5)]
def tb(a,b,o_,g,low=False):
    hs=((.3,1.6,3.) if a>600 else (.8,2.9,5.)) if low else (.8,3.,5.5)
    return loftrect([(y,Bx(y,Z(y)+o_)-9,Fx(y,Z(y)+o_)+h_,Z(y)+o_-.9-g,Z(y)+o_+.9+g) for y,h_ in zip((a-g,(a+b)/2,b+g),hs)])
# ---------- blades
def blade(Ci,Co,G,lower=False,g=0.,n=9):
    "crest from the bar (Ci) to the outer end (Co); foot line G (y,z) lies on the hollow's floor"
    s=np.linspace(0,1,n); G=np.asarray(G); 
    u_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G,axis=0),axis=1))]; gi=CubicSpline(u_/u_[-1],G)(np.linspace(0,1,60)); pc_=np.polyfit(np.linspace(0,1,60),gi,3); gi=np.stack([np.polyval(pc_[:,k],s) for k in(0,1)],1); C=np.array([Co+(Ci-Co)*t for t in s]); bow=np.sin(np.pi*s)*.5
    secs=[]
    for j,t in enumerate(s):
        y,z_=gi[j]; P=np.array([Fx(y,z_)+.16,y,z_]); c=C[j]+np.array([bow[j],0,0]); c[0]=max(c[0],Fx(c[1],c[2])+1.6*(1.15 if not lower else .8)); ax=c-P; H=np.linalg.norm(ax); ax/=H; tg=(Ci-Co)/np.linalg.norm(Ci-Co); nn=np.cross(tg,ax); nn/=np.linalg.norm(nn); nn*=np.sign(nn[1]); r=(1.15+.35*t if not lower else .75+.45*t)+g
        th=np.linspace(0,np.pi,9); cap=[c-ax*r+nn*r-nn*r*np.cos(a)+ax*r*np.sin(a) for a in th]; Pb=P+nn*2*r*1.0
        # the back of the foot rests on the floor too: follow the back face down to it
        e_=cap[-1]; tt=np.linspace(0,H+8,60); k=[(e_-ax*t)[0]-Fx(*(e_-ax*t)[1:])-.16 for t in tt]; i_=next((i for i,v in enumerate(k) if v<0),len(tt)-1); t_=tt[i_]-(tt[1]*(k[i_])/(k[i_]-k[i_-1]) if i_>0 else 0); Pb=e_-ax*max(t_,.25)
        FT.append((t,P,Pb)); secs.append(cq.Wire.assembleEdges([cq.Edge.makeLine(V(*P),V(*cap[0])),cq.Edge.makeSpline([V(*q) for q in cap]),cq.Edge.makeLine(V(*cap[-1]),V(*Pb)),cq.Edge.makeLine(V(*Pb),V(*P))]))
    return pos(cq.Solid.makeLoft(secs,False))
def toz(a,b,o_):
    "carry the line a-b on until it is o_ from the bar's centreline"
    n_=b-a; n_=n_/abs(n_[-1]); k=abs(b[-1]-(Z(b[-2])+o_)); q=b+n_*k; return q

def foottab(FT,w,g,low):
    "a tab under the blade, inside its footprint, along its foot line"
    tt=np.array([f_[0] for f_ in FT]); C=np.array([(f_[1]+f_[2])/2 for f_ in FT]); of=np.array([abs(c[2]-Z(c[1])) for c in C]); a_,b_=(8.6,14.6) if low else (9.,16.5)
    k=int(np.argmin(of)) ; o=of[::-1] if of[0]>of[-1] else of; tq=tt[::-1] if of[0]>of[-1] else tt; m=int(np.argmin(o)); o=o[m:]; tq=tq[m:]
    ca,cb=[np.array([np.interp(np.interp(v,o,tq),tt,C[:,j]) for j in(0,1,2)]) for v in(a_,b_)]; e=(cb-ca)[1:]; e/=np.linalg.norm(e); n_=np.array([-e[1],e[0]]); W=[]
    for c,s_ in((ca,-1),(cb,1)):
        q=c[1:]+e*s_*g; top=Fx(*q)+(.75 if g==0 else 1.5); bot=Bx(*q)-(3. if g==0 else 9.)
        p1,p2=q+n_*(w/2+g),q-n_*(w/2+g); W.append(cq.Wire.makePolygon([V(bot,*p1),V(top,*p1),V(top,*p2),V(bot,*p2)],close=True))
    return pos(cq.Solid.makeLoft(W,True))
FT=[]; f=np.load('feet.npz'); BL=[]; TB=[]; TS=[]; PAR=dict(u1=(3.,9),l1=(2.6,7),u2=(1.,9),l2=(3.3,9),u3=(1.,9),l3=(1.,5))
for i in(1,2,3):
    for o_,i_,g,low,sg in((pt[f'u{i}o'],pt[f'u{i}i'],d[f'G{i}'][:,1:][::6],False,1.),(pt[f'l{i}o'],pt[f'l{i}i'],f[f'H{i}'][:,:2][::-1],True,-1.)):
        g=g[abs(g[:,1]-np.array([Z(y) for y in g[:,0]]))>7.2]; g=np.vstack([g,toz(g[-2],g[-1],sg*(6.4 if low else 5.5))]); g=g.copy(); g=g[g[:,0]<o_[1]-1.8] if low and i==1 else g; g[0]+=(g[1]-g[0])/np.linalg.norm(g[1]-g[0])*(.18 if low and i==1 else 0); ce,nn_=PAR[('l' if low else 'u')+str(i)]; FT.clear(); b_=blade(toz(o_,i_,sg*ce),o_+(i_-o_)/np.linalg.norm(i_-o_)*(1.2 if not low else 1.5),g,low,n=nn_); q=b_; say('  blade',i,low,b_.isValid(),q.isValid(),round(mv(b_)),round(mv(q))); BL.append(q); TB.append(foottab(FT,1. if low else 1.7,0,low)); TS.append(foottab(FT,1. if low else 1.7,.27,low))
say('blade tabs',[round(mv(q),1) for q in TB],[round(mv(q),1) for q in TS])
lo_=lambda y:barsec(y)[4]; Wd=lambda y:float(pw(N(y)))*tip(y)+.28
def plan(ys,end):
    "the bar's outline seen from outside plus 0.35, cut straight through; round at the bar's tip"
    up=[(y,Z(y)+Wd(y)) for y in ys]; dn=[(y,Z(y)-Wd(y)) for y in ys]; tipp=(Y0-.35,Z(Y0)) if end=='front' else (Y1+.35,Z(Y1))
    c=up[::-1]+[tipp]+dn if end=='front' else up+[tipp]+dn[::-1]
    return outline([c,[c[-1],c[0]]],690,900)
gf=plan([Y0+.6,Y0+1.6,Y0+3.5,Y0+6,Y0+10,388,395,401],'front'); gr_=plan([745,760,775,788,Y1-5,Y1-3,Y1-1.5,Y1-.5],'rear')
_ys=[398.5,410,430,460,500,540,590,640,690,747]; pm=outline([[(y,Z(y)+Wd(y)) for y in _ys],[(_ys[-1],Z(_ys[-1])+Wd(_ys[-1])),(_ys[-1],Z(_ys[-1])-Wd(_ys[-1]))],[(y,Z(y)-Wd(y)) for y in _ys[::-1]],[(_ys[0],Z(_ys[0])-Wd(_ys[0])),(_ys[0],Z(_ys[0])+Wd(_ys[0]))]],700,880)
Lo=np.array([lo_(min(max(y,Y0+.05),Y1-.05)) for y in GY])[:,None]*np.ones((1,len(GZ))); gm=pm.intersect(Sl(np.full_like(d['F'],890.),Lo-.25))
deep=Sl(np.full_like(d['F'],890.),Lo-.1); gf=gf.intersect(deep); gr_=gr_.intersect(deep); groove=[gf,gr_,gm]
cuts=[None]+[ta(a,b,.3) for a,b in MAIN]+TS
bp=np.array([pt[k][1:] for k in('TL','BL','BR','TR')]); cen=bp.mean(0); bq=cen+(bp-cen)*1.0
pk=cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(740,*p) for p in bq],close=True),[],V(120,0,0)); fl,_,_=slab(d['F']+6,d['F']-1.1); pocket=pk.intersect(fl); say('pocket',pocket.isValid(),round(pocket.Volume(),1))
say('blades',[b.isValid() for b in BL],[round(b.Volume()) for b in BL])
pickle.dump(dict(body=body.exportBrep('x1.brep') if 0 else None),open('x','wb'))
import os
body.exportBrep('body1.brep')
tabs=[ta(a+.5,b-.5,0) for a,b in MAIN]; tab2=TB
for i,t in enumerate(tabs+tab2): t.exportBrep(f'tab{i}.brep')
for n_,s_ in [('bar',bar),('rl',rl)]+[(f'blade{i}',b) for i,b in enumerate(BL)]: s_.exportBrep(f'{n_}.brep')
for i_,c_ in enumerate(groove+cuts[1:]): c_.exportBrep(f'cut{i_}.brep')
pickle.dump(dict(ps=[(p[0],p[2]) for p in ps]),open('ps.pkl','wb'))
for i,p in enumerate(ps): pass
np.savez('posts.npz',**{p[0]:np.array(p[2]) for p in ps})
def trycut(b,c_,name,v0):
    for k_,(dx,dy,dz) in enumerate([(0,0,0),(0,.05,.03),(.04,-.06,0),(-.05,.03,-.04),(0,.1,.06)]):
        r=b.cut(*[q.moved(cq.Location(V(dx,dy,dz))) for q in c_],tol=1e-3 if k_%2 else None)
        if not r.Solids(): say('  -',name,k_,'empty'); continue
        r=one(r); v1=mv(r); ok=r.isValid() and v0-7500<v1<v0-3; say('  -',name,k_,round(v1-v0),ok)
        if ok: return r,v1
    say('FAILED',name); return b,v0
v3=v2
for name,c_ in(('groove front',[gf]),('groove rear',[gr_]),('groove middle',[gm]),('slots',cuts[1:7]),('blade slots',cuts[7:]),('pocket',[pocket])): body,v3=trycut(body,c_,name,v3); body.exportBrep('bodyc.brep')
say('cuts',body.isValid())

body.exportBrep('body.brep')
