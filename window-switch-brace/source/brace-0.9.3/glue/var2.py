from var import *
PX,PY=None,None
def disc(cx,cy,r,za,zb):
    a=((xc[:,None]-cx)**2+(yc[None]-cy)**2)<r*r;V=np.zeros((nx,ny,nz),bool);V[:,:,(zc>za)&(zc<zb)]=a[...,None];return V
# post place from the trim itself, just below its foot
k=np.argmin(abs(zc+9));q=np.argwhere(Tw[:,:,k]);q=q[(yc[q[:,1]]>27)&(abs(xc[q[:,0]])<6)];PX,PY=-.25,32.5
def build(kind):
    arm=prism([[-19,22.4],[-19,25.9],[PX-5.4,PY+5.4],[PX,PY+7.6],[PX+5.4,PY+5.4],[PX+7.6,PY],[PX+7.6,26.3],[9.8,26.3],[9.8,22.4]],-18.7,TOP)
    B=b|front(26.3,-19)|arm
    cup=disc(PX,PY,4.8,-15.7,TOP)|disc(PX,PY,6.6,-5.2,TOP);B&=~cup
    un,sl=glues(B,Tt);post=cup&~Tt&~B;post[:,:,zc>TOP]=False
    rear=np.zeros_like(B)
    if kind in('E','F','G','H'):
        bl=prism([[-19,-31],[9.8,-31],[9.8,-23.2],[-19,-23.2]],BOT,TOP);B|=bl
        # trough round the front arm of the trim's rear rib
        tr=prism([[-6.3,-32],[-1.6,-32],[-1.6,-24.3],[-6.3,-24.3]],-9.5,TOP);B&=~tr;un,sl=glues(B,Tt);rear=tr&~Tt&~B
    if kind=='W':   # wider inner wall toward the shifter, slanted along the opening's rim, and a deeper rear wall
        B|=prism([[-19,25.9],[-30,-31],[-13.1,-31],[-13.1,22]],BOT,TOP)|(prism([[-30,-31],[9.8,-31],[9.8,-23.2],[-30,-23.2]],BOT,TOP)&~rib);un,sl=glues(B,Tt)
    if kind=='X':   # as W, with glue also round the front arm of the rear rib
        tr=prism([[-6.3,-32],[-1.6,-32],[-1.6,-24.3],[-6.3,-24.3]],-9.5,TOP)
        B|=prism([[-19,25.9],[-26,-31],[-13.1,-31],[-13.1,22]],BOT,TOP)|prism([[-26,-31],[9.8,-31],[9.8,-23.2],[-26,-23.2]],BOT,TOP);B&=~tr;un,sl=glues(B,Tt);rear=tr&~Tt&~B
    if kind=='R': B|=(prism([[-19,-31],[9.8,-31],[9.8,-23.2],[-19,-23.2]],BOT,TOP)&~rib);un,sl=glues(B,Tt)
    Z=np.zeros_like(un)
    if kind=='P': return B,Z,sl,post,rear
    if kind=='Q': return B,Z,Z,post,rear
    if kind=='F': return B,un,Z,Z,Z       # bead under the trim only
    if kind=='G': return B,Z,Z,post,rear  # only the pockets
    if kind=='H': return B,un,Z,post,rear # pockets and under the trim
    return B,un,sl,post,rear
def rep2(name,e,S,G,ax=None):
    """largest pull and shear averaged over about 3 x 3 x 1 mm"""
    if not G.any(): return
    T=np.zeros((nx,ny,nz,6),np.float32);T[e[:,0],e[:,1],e[:,2]]=S;from scipy.ndimage import uniform_filter as uf
    sz=(5,3,5);w=np.maximum(uf(G.astype(np.float32),sz),1e-6);Q=np.stack([uf(T[...,i]*G,sz)/w for i in range(6)],-1)[G]
    M=np.zeros((len(Q),3,3));M[:,0,0],M[:,1,1],M[:,2,2]=Q[:,0],Q[:,1],Q[:,2];M[:,0,1]=M[:,1,0]=Q[:,3];M[:,1,2]=M[:,2,1]=Q[:,4];M[:,0,2]=M[:,2,0]=Q[:,5];ev=np.linalg.eigvalsh(M)
    p=ev[:,2];s=(ev[:,2]-ev[:,0])/2;i=p.argmax();g=np.argwhere(G)[i];print(f'  {name:12s} pull peak {p.max():5.2f} (95% of glue below {np.percentile(p,95):4.2f})  shear peak {s.max():5.2f} (95%: {np.percentile(s,95):4.2f}) MPa, worst at x {xc[g[0]]:.0f} y {yc[g[1]]:.0f} z {zc[g[2]]:.0f}, volume {G.sum()*hx*hy*hz/1000:.2f} ml')
if __name__=='__main__':
    kd=sys.argv[1];ld=(0,13.5) if sys.argv[2]=='f' else (0,-14.5);
    if kd=='0': B=b;un,sl=glues(B,Tt);po=re=np.zeros_like(un)
    else: B,un,sl,po,re=build(kd)
    o=(B&Tt).sum();B=B&~Tt;e,S,d,ne,rr,q=solve(B,Tt,un|sl|po|re,ld);print(kd,sys.argv[2],'post at %.1f %.1f'%(PX,PY),'overlap',o,'el',ne,'down %.2f'%d,'res %.0e'%rr)
    for n,G in(('under trim',un),('sleeve side',sl),('post cup',po),('rib trough',re)): rep2(n,e,S,G)
