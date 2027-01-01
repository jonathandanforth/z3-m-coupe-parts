"""Texture sample tiles for the M Coupe parts. Builds print meshes and page previews.
All sizes in mm. Face-up tiles lie on z=0. Face-out tiles stand on z=0 with the sample face toward -Y."""
import sys, numpy as np, manifold3d as m3
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
W = 40.0; H = 31.88         # face-up tiles are W x W, standing tiles W x H: 0.20 + 198 layers of 0.16
T = 3.24                    # flat tile: 0.20 first layer + 19 layers of 0.16
T_TOP, T_FOOT = 5.0, 9.0    # standing tile thickness, top and foot
R = 3.0                     # corner radius
LAYER = 0.16; LINE = 0.42
TILES = [ # n, name, orientation
 (1,'PLAIN','out'),(2,'FINE','out'),(3,'COARSE','out'),(4,'LEATHER','out'),(5,'RIBS','out'),
 (6,'PLAIN','up'),(7,'SATIN','up'),(8,'RINGS','up'),(9,'MAZE','up'),
 (10,'LEATHER','up'),(11,'WEAVE','up'),(12,'DIAMOND','up'),(13,'PEBBLE','down')]

def man(v, f): 
    m = m3.Manifold(m3.Mesh(np.asarray(v, np.float32), np.asarray(f, np.uint32)))
    assert m.status() == m3.Error.NoError, m.status(); return m
def field(u, v, h, z0=0., flip=None):
    """Closed solid under the height field h[i,j] over u[i], v[j]. flip: use the other diagonal."""
    n, k = len(u), len(v); U, V = np.meshgrid(u, v, indexing='ij')
    top = np.c_[U.ravel(), V.ravel(), h.ravel()]
    idx = np.arange(n*k).reshape(n, k); a, b, c, d = idx[:-1,:-1], idx[1:,:-1], idx[1:,1:], idx[:-1,1:]
    if flip: t = np.r_[np.c_[a.ravel(),b.ravel(),d.ravel()], np.c_[b.ravel(),c.ravel(),d.ravel()]]
    else:    t = np.r_[np.c_[a.ravel(),b.ravel(),c.ravel()], np.c_[a.ravel(),c.ravel(),d.ravel()]]
    ring = np.r_[idx[:-1,0], idx[-1,:-1], idx[:0:-1,-1], idx[0,:0:-1]]; m = len(ring); o = n*k
    bot = np.c_[top[ring,:2], np.full(m, z0)]; ctr = [[u.mean(), v.mean(), z0]]
    q = np.arange(m); p = (q+1) % m
    s = np.r_[np.c_[ring[q],o+q,o+p], np.c_[ring[q],o+p,ring[p]], np.c_[o+p,o+q,np.full(m,o+m)]]
    return man(np.r_[top, bot, ctr], np.r_[t, s])
def rrect(w, h, r, z0, z1, cx=0, cy=0):
    c = m3.CrossSection.square([w-2*r, h-2*r], True).offset(r, m3.JoinType.Round, 2, 48)
    return c.extrude(z1-z0).translate([cx, cy, z0])
def text(s, size, depth):
    p = TextPath((0,0), s, size=size/0.72, prop=FontProperties(family='DejaVu Sans', weight='bold'))
    c = m3.CrossSection([(np.asarray(q)[:-1] if np.allclose(q[0],q[-1]) else np.asarray(q))[::-1] for q in p.to_polygons()])
    # stencil bars: tie the middles of A, B, D, 0, 6... to the rest, so no loose dots land on the first layer
    for q in c.to_polygons():
        q = np.asarray(q); x, y = q.T
        if (x*np.roll(y,-1)-np.roll(x,-1)*y).sum() < 0:
            m = (x.min()+x.max())/2; c = c - m3.CrossSection.square([.9, 3*size], True).translate([m, size/2])
    b = c.bounds(); return c.translate([-(b[0]+b[2])/2, 0]).extrude(depth)
def label(n, name, depth):
    return text(str(n), 12, depth).translate([0, 2, 0]) + text(name, 5.0, depth).translate([0, -10, 0])

ss = lambda x: np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def leather(U, V, pitch, stretch, groove, seed=3):
    """0 in the creases, 1 on the pads. Creases are the walls between jittered, stretched cells."""
    g = np.random.default_rng(seed); s = pitch
    n = int(70/s); I, J = np.meshgrid(np.arange(-n,n), np.arange(-n,n))
    P = np.c_[(I+.5*(J%2)).ravel(), (J*.88).ravel()]*s + g.normal(0,.2*s,(I.size,2))
    # slow wander, so rows never line up
    k = s/1.25; wu = .45*s*np.sin(V/(3.6*k)+1.2)+.2*s*np.sin((U+V)/(2.9*k)); wv = .45*s*np.sin(U/(4.1*k)+.4)+.2*s*np.sin((U-V)/(3.3*k)+2)
    a = np.deg2rad(18); X = (U*np.cos(a)+V*np.sin(a))/stretch+wu; Y = (-U*np.sin(a)+V*np.cos(a))*stretch**.5+wv
    d, i = cKDTree(P).query(np.c_[X.ravel(),Y.ravel()], k=2); A, B = P[i[:,0]], P[i[:,1]]
    e = (d[:,1]**2-d[:,0]**2)/(2*np.linalg.norm(A-B,axis=1))      # distance to the crease
    tall = g.uniform(.82,1,len(P))[i[:,0]]
    return (ss(e/groove)*tall).reshape(U.shape), e.reshape(U.shape)

def edge_round(u, r=2.5):
    x = np.clip(np.abs(u)-(W/2-r), 0, r); return np.sqrt(r*r-x*x)-r
def u_samples(step, r=2.5):
    mid = np.linspace(-(W/2-r), W/2-r, int(round((W-2*r)/step))+1); a = np.linspace(0,np.pi/2,max(6,int(3.9/step)))[1:]
    e = (W/2-r)+r*np.sin(a); return np.r_[-e[::-1], mid, e]

def standing(n, name, h, u, v, lab=True, flip=None):
    """h: relief above the nominal face (u across, v up)."""
    b = field(u, v, h+edge_round(u)[:,None]+20, 0, flip)                         # z is outward here
    prof = m3.CrossSection([[[0,0],[H,0],[H,20-T_TOP],[0,20-T_FOOT]]])     # (v, z) behind the back face
    wedge = prof.extrude(W+2).translate([0,0,-(W+2)/2])
    wedge = wedge.transform(np.array([[0,0,1,0],[1,0,0,0],[0,1,0,0]],float))
    b = b - wedge
    if lab:
        ang = np.degrees(np.arctan((T_FOOT-T_TOP)/H)); l = label(n, name, 3).mirror([1,0,0])
        zmid = 20-(T_TOP+T_FOOT)/2
        b = b - l.translate([0,0,-2.4]).rotate([ang,0,0]).translate([0,H/2-2,zmid])       # 0.6 deep, square to the back
    return b.transform(np.array([[1,0,0,0],[0,0,-1,20],[0,1,0,0]],float))   # face at y=0 looking -Y
def flat(n, name, h, u, v, lab=True, flip=None):
    b = field(u, v, h, 0, flip) ^ rrect(W, W, R, -1, 20)
    if lab: b = b - label(n, name, 1.36).mirror([1,0,0]).translate([0,0,-1])
    return b

def relief(n, step):
    """Modeled relief only: what the print file holds."""
    if n in (4,5):
        if n == 5: u = u_samples(.1)
        else: u = u_samples(step)
        v = np.linspace(0,H,2 if n==5 else int(H/step)+1); U,V = np.meshgrid(u,v,indexing='ij')
        fade = np.clip((W/2-np.abs(U))/1.2,0,1)
        if n == 4: return u, v, -.28*(1-leather(U,V-20,1.25,1.3,.34)[0])*fade
        # ribs: 1.6 pitch, flat-topped, 0.45 deep, cut only on the flat part of the face
        g = .5+.5*np.cos(2*np.pi*U/1.6); return u, v, -.45*ss((g-.25)/.6)*(np.abs(U)<17.6)
    u = np.linspace(-W/2,W/2,int(W/step)+1); v = u; U,V = np.meshgrid(u,v,indexing='ij')
    top = np.full(U.shape, T); inb = np.maximum(np.abs(U),np.abs(V)) < 18.5
    if n == 10: h = 2*LAYER*ss((leather(U,V,2.3,1.25,.34,5)[1]-.18)/.14); return u,v,np.where(inb,top-2*LAYER+h,top)
    if n == 12:
        # diamonds 4 x 2.6, three steps, flat tops
        d = np.abs(((U/4+.5)%1)-.5)*2+np.abs(((V/2.8+.5)%1)-.5)*2; d2 = np.minimum(d, 2-d)
        h = np.clip((1-d2-.13)/.62,0,1)*3*LAYER; return u,v,np.where(inb,top-3*LAYER+h,top)
    if n == 11:
        # 2 x 2 twill, 2.4 mm tows
        p = 2.4; i,j = np.floor(U/p),np.floor(V/p); over = ((i+j)%4)<2
        fu,fv = (U/p)%1-.5,(V/p)%1-.5
        k = (i+j)%4; along = np.where(over, k+fv+.5, (k-2)+fu+.5)               # 0..2 along the float
        across = np.where(over, np.abs(fu), np.abs(fv))
        inside = (across<.41)&(along>.09)&(along<1.91)
        return u,v,np.where(inb,top-3*LAYER+np.where(inside,np.where(over,3,2)*LAYER,0),top)
    return None
def build(n, step=.15, lab=True):
    _, name, o = TILES[n-1]; r = relief(n, step) if n in (4,5,10,11,12) else None
    if o == 'out':
        if r is None: u = u_samples(.3); v = np.array([0,H]); r = u, v, np.zeros((len(u),2))
        return standing(n, name, r[2], r[0], r[1], lab)
    if r is None:
        b = rrect(W,W,R,0,T); l = label(n,name,1.36)
        if n == 13: return b - l.translate([0,0,T-.48])
        return b - l.mirror([1,0,0]).translate([0,0,-1]) if lab else b
    return flat(n, name, r[2], r[0], r[1], lab)

def hilbert(o):
    p = np.array([[0,0]])
    for k in range(o):
        s = 2**k; p = np.r_[p[:,::-1], p+[0,s], p+[s,s], np.c_[2*s-1-p[:,1], s-1-p[:,0]]]
    return p
def preview(n):
    """Page only: adds the look that the slicer settings give, drawn to size."""
    _, name, o = TILES[n-1]; g = np.random.default_rng(n)
    if n in (2,3):
        t,d = ((.12,.4),(.3,.6))[n-2]; u = u_samples(d); v = np.linspace(0,H,101); return standing(n,name,g.uniform(-t,t,(len(u),len(v))),u,v)
    if n == 4: return build(4,.24)
    if n in (10,11,12): return build(n,.25)
    if n in (1,5,7): return build(n)
    cut = label(n,name,1.36).mirror([1,0,0]).translate([0,0,-1])
    rim = .84; 
    if n == 6:
        k = 134; u = np.linspace(-20,20,k+1); I,J = np.meshgrid(range(k+1),range(k+1),indexing='ij'); return flat(6,name,T-.05*((I+J)%2),u,u,True,True)
    if n == 9:
        N = 92; P = hilbert(7); P = P[(P<N).all(1)]; seq = hilbert(7); hh = np.zeros((2*N+1,2*N+1))
        hh[2*P[:,0]+1,2*P[:,1]+1] = 1
        a,b = seq[:-1],seq[1:]; ok = (a<N).all(1)&(b<N).all(1); q = (a+b)[ok]+1; hh[q[:,0],q[:,1]] = 1
        u = (np.arange(2*N+1)-N)*.21; hh[[0,-1]] = 1; hh[:,[0,-1]] = 1
        inner = field(u,u,T-.07*(1-hh)); keep = rrect(W,W,R,0,T)-rrect(38.3,38.3,R-.84,T-.3,T+1); return ((inner^rrect(38.3,38.3,R-.84,-1,9))+keep) - cut
    if n == 8:
        r = np.arange(1,136)*.21; a = np.linspace(0,2*np.pi,181)[:-1]; A,Rr = np.meshgrid(a,r); z = T-.07*((np.arange(1,136)%2)[:,None]*np.ones_like(A))
        m = len(a); v = np.r_[[[0,0,T]],np.c_[(Rr*np.cos(A)).ravel(),(Rr*np.sin(A)).ravel(),z.ravel()],np.c_[r[-1]*np.cos(a),r[-1]*np.sin(a),0*a],[[0,0,0]]]
        ix = 1+np.arange((len(r)+1)*m).reshape(-1,m); nx = np.roll(ix,-1,1)
        f = np.r_[np.c_[np.zeros(m,int),ix[0],nx[0]],np.c_[ix[:-1].ravel(),ix[1:].ravel(),nx[1:].ravel()],np.c_[ix[:-1].ravel(),nx[1:].ravel(),nx[:-1].ravel()],np.c_[np.full(m,len(v)-1),nx[-1],ix[-1]]]
        keep = rrect(W,W,R,0,T)-rrect(38.3,38.3,R-.84,T-.3,T+1); return ((man(v,f)^rrect(38.3,38.3,R-.84,-1,9))+keep) - cut
    if n == 13:   # shown bottom up
        k = 135; h = gaussian_filter(g.normal(size=(k,k)),1.0); h = .045*h/h.std(); u = np.linspace(-20,20,k)
        return flat(13,name,T+np.clip(h,-.1,.12),u,u,False) - label(13,name,1.48).mirror([1,0,0]).translate([0,0,-1])
def stl(m, path):
    q = m.to_mesh(); v = q.vert_properties[:,:3]; t = v[q.tri_verts]; nn = np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); nn /= np.linalg.norm(nn,axis=1)[:,None]+1e-20
    a = np.zeros(len(t),dtype=[('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]); a['n']=nn; a['v']=t
    open(path,'wb').write(b'\0'*80+np.uint32(len(t)).tobytes()+a.tobytes())
if __name__ == '__main__':
    out = sys.argv[1]; which = sys.argv[2]
    for n in ([int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(1,14)):
        m = build(n) if which == 'print' else preview(n)
        m = m.simplify(.004 if which=='print' else (.006 if n in (6,8,9,13) else .012))
        _,name,o = TILES[n-1]; stl(m, f'{out}/t{n:02d}_{name.lower()}_{o}.stl')
        print(n,name,o,'tris',m.num_tri(),'pieces',len(m.decompose()),'size',np.round(np.array(m.bounding_box()),2),'cm3',round(m.volume()/1000,2))
