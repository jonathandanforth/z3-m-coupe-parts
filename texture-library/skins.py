"""Texture library: wraps a texture round any closed mesh, in any direction, ready to print whichever way up.

    from skins import skin
    textured = skin(mesh, 'leather')                       # trimesh in, trimesh out, mm
    textured = skin(mesh, 'leather', keep=lambda p, n: weight)   # weight 0..1 per point: 0 leaves the surface alone

Rules every texture here follows, so that print direction doesn't matter:
  * it is carved inward from the original surface, so outside sizes never grow
  * features are at least about 0.8 mm wide (two 0.42 mm lines) and at least two 0.16 mm layers deep
  * no grain direction, and slopes stay gentle, so walls, tops and undersides look alike
On gently curved tops, layer steps show like contour lines through hammered, likely dimple, and bare smooth faces (printed 28 December 2026).
Not for mating faces, snap fits, threads or walls under about 1.6 mm: mask those off with keep."""
import numpy as np, trimesh, manifold3d as m3
from scipy.spatial import cKDTree
from scipy import sparse
ss = lambda x: np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))

def refine(mesh, edge):
    m = m3.Manifold(m3.Mesh(np.asarray(mesh.vertices,np.float32), np.asarray(mesh.faces,np.uint32)))
    assert m.status() == m3.Error.NoError, m.status()
    q = m.refine_to_length(edge).to_mesh(); return trimesh.Trimesh(q.vert_properties[:,:3], q.tri_verts, process=False)

class Seeds:
    """Points spread over the surface, about `pitch` apart. Normals count in the distance, so two sides of a thin wall don't mix."""
    def __init__(s, mesh, pitch, relax=0, seed=1):
        g = np.random.default_rng(seed); s.w = .5*pitch; n = int(mesh.area/pitch**2*(60 if relax>5 else 14))
        s.mesh, s.pitch, s.g = mesh, pitch, g
        p, f = trimesh.sample.sample_surface(mesh, n, seed=seed); b = mesh.face_normals[f]
        P = np.c_[p, b*s.w]; t = cKDTree(P); alive = np.ones(n,bool); pick = []
        for i, nb in enumerate(t.query_ball_point(P, pitch*.80)):      # dart throwing
            if alive[i]: pick.append(i); alive[nb] = False
        S = P[pick]
        for _ in range(relax):                                          # even the spacing out
            k = cKDTree(S).query(P)[1]; c = np.bincount(k, minlength=len(S))[:,None]
            S = np.c_[tuple(np.bincount(k, P[:,j], len(S)) for j in range(6))]/np.maximum(c,1)
            S = P[t.query(S)[1]]
        s.S = S; s.tree = cKDTree(S)
    def near(s, p, n):
        """distance to the nearest seed, distance to the crease between cells, index of the cell"""
        d, i = s.tree.query(np.c_[p, n*s.w], k=2); A, B = s.S[i[:,0]], s.S[i[:,1]]
        s.pair = np.sort(i,1); return d[:,0], (d[:,1]**2-d[:,0]**2)/(2*np.linalg.norm(A-B,axis=1)+1e-9), i[:,0]
def wander(p, size, amp):
    q = p/size; return p+amp*np.c_[np.sin(q[:,1]+1.3*np.sin(q[:,2])), np.sin(q[:,2]+1.7+1.3*np.sin(q[:,0])), np.sin(q[:,0]+.6+1.3*np.sin(q[:,1]))]

def joined(pairs, n, g, size):
    """Creases to leave out so that grains print in groups of up to `size`: middling creases first, so the look changes least."""
    k, c = np.unique(pairs[:,0]*n+pairs[:,1], return_counts=True); k, c = k[c > .35*np.median(c)], c[c > .35*np.median(c)]
    top = np.arange(n); count = np.ones(n,int); out = []
    def root(x):
        while top[x] != x: x = top[x]
        return x
    for turn in range(2, size+1):                                       # pairs first, then threes: few grains stay alone
        for e in k[np.argsort(np.abs(c/np.median(c)-1.1)+g.uniform(0,.5,len(k)))]:
            a, b = root(e//n), root(e%n)
            if a != b and count[a]+count[b] <= turn: top[b] = a; count[a] += count[b]; out.append(e)
    return np.sort(np.array(out))

# each returns depth below the original surface, mm (>= 0)
def leather(mesh, p, n, pitch=1.2, depth=.32, crease=.36, faint=.25, up=None, group=3, seed=1):
    """The default leather: the tight grain of tile 4. up: the direction that faces up in the print. There, about a
    fifth of the creases are left out so grains print in groups of `group`; alone, they would be loose dots that feel like sandpaper.
    Even so it failed on a level face-up tile (22). On gently curved tops it printed well (16)."""
    s = Seeds(mesh, pitch, 0, seed); q = wander(wander(p, 1.1*pitch, .19*pitch), .6*pitch, .06*pitch)
    d, i = s.tree.query(np.c_[q, n*s.w], k=3); N = len(s.S); S = s.S
    low = s.g.uniform(0,.2,N)[i[:,0]]; out = np.zeros(len(p)); skip = None
    flat = 0 if up is None else ss((n@(np.asarray(up,float)/np.linalg.norm(up))-.80)/.12)
    if up is not None: skip = joined(np.sort(i[:,:2],1), N, s.g, group)
    for j in (1,2):
        pr = np.sort(i[:,[0,j]],1); e = (d[:,j]**2-d[:,0]**2)/(2*np.linalg.norm(S[i[:,0]]-S[i[:,j]],axis=1)+1e-9)
        a = (pr*[12.9898,78.233]).sum(1); deep = 1-faint+faint*np.minimum(1,1.7*np.abs(np.sin(a)))                # some creases are fainter
        if skip is not None: key = pr[:,0]*N+pr[:,1]; deep = deep*(1-flat*(skip[np.minimum(np.searchsorted(skip,key),len(skip)-1)]==key))
        out = np.maximum(out, (1-ss(e/crease))*deep)
    return depth*(low*(1-flat)+(1-low*(1-flat))*out)
def coarse_leather(mesh, p, n, pitch=2.15, depth=.38, crease=.45, faint=.3, **kw):
    """Pebbled, coarse leather: the big grain of flat tile 10."""
    return leather(mesh, p, n, pitch, depth, crease, faint, **kw)
def stipple(mesh, p, n, pitch=1.05, depth=.34, seed=2):
    s = Seeds(mesh, pitch, 0, seed); d, e, i = s.near(p, n); tall = s.g.uniform(.45,1,len(s.S))[i]
    return depth*(1-tall*ss(np.minimum(e/.42, 1)))
def pebble(mesh, p, n, pitch=2.6, depth=.50, seed=3):
    s = Seeds(mesh, pitch, 0, seed); _, e, i = s.near(wander(p, 3, .2), n); x = np.clip(e/(.46*pitch),0,1)
    return depth*(1-np.sqrt(1-(1-x)**2*.98)+.02*0)*1.0
def hammered(mesh, p, n, pitch=5.0, depth=.50, seed=4):
    s = Seeds(mesh, pitch, 1, seed); q = np.c_[p, n*s.w]; d, i = s.tree.query(q, k=4)
    k = 1.6; f = -np.log(np.exp(-k*(d-d[:,:1])).sum(1))/k+d[:,0]            # soft minimum rounds the crests
    return depth*np.clip(1-(np.maximum(f,0)/(.62*pitch))**2,0,1)
def dimple(mesh, p, n, pitch=3.3, depth=.50, width=2.5, seed=5):
    s = Seeds(mesh, pitch, 90, seed); d, _, _ = s.near(p, n); return depth*.5*(1+np.cos(np.pi*np.clip(d/(width/2),0,1)))
def web(mesh, p, n, pitch=3.8, depth=.40, rib=.95, seed=6):
    s = Seeds(mesh, pitch, 90, seed); _, e, _ = s.near(p, n); return depth*ss((e-rib*.32)/.42)
def flow(mesh, p, n, wave=2.7, depth=.42, seed=7):
    """Fingerprint-like lines that grow over the surface by themselves (a reaction-diffusion pattern)."""
    s = Seeds(mesh, wave/5, 0, seed); P = s.S.copy(); P[:,3:] *= (.35*wave)/s.w; t = cKDTree(P); r1 = .17*wave; r2 = 1.6*r1
    M = t.sparse_distance_matrix(t, 3*r2, output_type='coo_matrix')
    def G(r):
        A = sparse.coo_matrix((np.exp(-M.data**2/(2*r*r)),(M.row,M.col)),shape=M.shape).tocsr()+sparse.identity(len(P))*(1 if not (M.row==M.col).any() else 0)
        return sparse.diags(1/np.asarray(A.sum(1)).ravel())@A
    K = G(r1)-G(r2); u = s.g.normal(0,.1,len(P))
    for _ in range(120): u = np.tanh(9*(K@u))
    d, i = t.query(np.c_[p, n*.35*wave], k=14); w = np.exp(-d**2/(2*(.14*wave)**2)); v = (w*u[i]).sum(1)/w.sum(1)
    return depth*(1-ss((v/.55+1)/2))
SKINS = dict(leather=leather, coarse_leather=coarse_leather, stipple=stipple, pebble=pebble, hammered=hammered, dimple=dimple, web=web, flow=flow)

def skin(mesh, name, keep=None, edge=.2, tidy=.004, allow_flat=False, **kw):
    """Wrap texture `name` round `mesh`. edge: mesh fineness in mm. kw: pitch, depth and so on, to override the texture's own sizes.
    The tight leather fails on level faces that print face up (tile 22, printed 28 December 2026), so with `up` given it stops there."""
    m = refine(mesh, edge); p, n = np.asarray(m.vertices), np.asarray(m.vertex_normals)
    h = SKINS[name](mesh, p, n, **kw)
    if keep is not None: h = h*np.clip(keep(p, n),0,1)
    if name == 'leather' and kw.get('up') is not None and not allow_flat:
        u = np.asarray(kw['up'],float); level = (m.face_normals@(u/np.linalg.norm(u)) > .9995) & (h[m.faces].max(1) > .05); a = m.area_faces[level].sum()
        if a > 100: raise ValueError(f'{a:.0f} mm2 of this part is level and prints face up, where the tight leather failed (tile 22). Use coarse_leather, ironed satin or maze there, mask it with keep, or print that face standing.')
    q = m3.Manifold(m3.Mesh(np.asarray(p-n*h[:,None],np.float32), np.asarray(m.faces,np.uint32)))
    assert q.status() == m3.Error.NoError, q.status()
    q = q.simplify(tidy).to_mesh(); return trimesh.Trimesh(q.vert_properties[:,:3], q.tri_verts, process=False)
