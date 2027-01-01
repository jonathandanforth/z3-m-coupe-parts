"""Plate 2: a handle and a low lid-like shape, each in 8 textures. usage: shapes.py OUTDIR print|preview [numbers]"""
import sys, numpy as np, trimesh, manifold3d as m3
sys.path[:0]=['../texture-library','../texture-tiles/source']; import tiles
from skins import skin
SET = {14:'smooth',15:'stipple',16:'leather',17:'pebble',18:'hammered',19:'dimple',20:'flow',21:'web'}
TAG = {18:'HAMMER'}
def rings(r, z, A, B, cx, cy, tw, pw, nu=180):
    """stacked superellipses, closed by a pole at the top and a flat foot"""
    a = np.linspace(0,2*np.pi,nu,endpoint=False); c,s = np.cos(a),np.sin(a); V = [[0,0,0.]]
    for k in range(len(r)-1):
        e = 2/pw[k]; x = A[k]*r[k]*np.sign(c)*abs(c)**e; y = B[k]*r[k]*np.sign(s)*abs(s)**e
        V += list(np.c_[x*np.cos(tw[k])-y*np.sin(tw[k])+cx[k], x*np.sin(tw[k])+y*np.cos(tw[k])+cy[k], np.full(nu,z[k])])
    V[0] = [cx[0],cy[0],0]; V.append([cx[-1],cy[-1],z[-1]]); V = np.array(V)
    ix = 1+np.arange((len(r)-1)*nu).reshape(-1,nu); nx = np.roll(ix,-1,1); top = len(V)-1
    F = np.r_[np.c_[0*a.astype(int),nx[0],ix[0]], np.c_[ix[:-1].ravel(),nx[:-1].ravel(),nx[1:].ravel()], np.c_[ix[:-1].ravel(),nx[1:].ravel(),ix[1:].ravel()], np.c_[ix[-1],nx[-1],np.full(nu,top)]]
    return V, F
def grip():
    """standing handle: finger waves, lean, twist and a rounded end, so it faces every way"""
    H = 46.; zc = 36.5
    lin = np.linspace(0,zc,90); arc = np.linspace(0,np.pi/2,32)[1:]
    body = lambda z: 1-.13*np.exp(-((z-8)/5.)**2)+.10*np.exp(-((z-18)/5.5)**2)-.09*np.exp(-((z-28)/5.)**2)+.04*np.exp(-((z-37)/5.)**2)
    z = np.r_[lin, zc+(H-zc)*np.sin(arc)]; r = np.r_[body(lin), body(zc+(H-zc)*np.sin(arc))*np.cos(arc)]; r[-1] = 0
    s = z/H; o = np.ones_like(z)
    return rings(r, z, 14*o, 10*o, 4.0*np.sin(np.pi*s*.95), 0*z, np.deg2rad(40)*s*s*(3-2*s), 2.4*o)
def lid():
    """low shape: a dome that leans, rolled edges and a thumb scoop, mostly facing up"""
    H = 13.; q = np.linspace(0,1,80)**.85; a = q*np.pi/2; z = H*np.sin(a)**1.0; r = np.cos(a)**.62; r[-1] = 0; z[-1] = H; o = np.ones_like(z)
    V,F = rings(r, z, 23*o, 15.5*o, 2.5*(z/H)**2, 1.0*(z/H)**2, 0*z, 2.5*o)
    w = np.exp(-(((V[:,0]+7)/8.)**2+((V[:,1]-1)/7.)**2)**1.0); V[:,2] -= 3.4*w*np.clip(V[:,2]/9,0,1)**2; return V,F
def text_cut(n, both):
    t = tiles.text(str(n), 8.5 if both else 8.0, 1.36).translate([0, (.5 if both else -4.0), 0])
    if both: t = t+tiles.text(TAG.get(n, SET[n].upper()), 4.6, 1.36).translate([0,-8.0,0])
    return t.mirror([1,0,0]).translate([0,0,-1])
def make(n, kind, fine):
    V,F = grip() if kind == 'handle' else lid(); m = trimesh.Trimesh(V,F,process=False)
    assert m.is_watertight and m.volume > 0
    foot = lambda p,nn: tiles.ss((p[:,2]-.5)/1.3)                      # texture fades out just above the plate
    if n == 14: m = m if fine else trimesh.Trimesh(*(lambda q:(q.vert_properties[:,:3],q.tri_verts))(tiles.man(m.vertices,m.faces).simplify(.01).to_mesh()),process=False)
    else: m = skin(m, SET[n], keep=foot, **({'up':(0,0,1)} if SET[n]=='leather' else {}), edge=.22 if fine else (.42 if kind == 'lid' else .5), tidy=.01 if fine else .06)
    b = tiles.man(m.vertices, m.faces)-text_cut(n, kind == 'lid'); q = b.to_mesh(); return b
if __name__ == '__main__':
    for n in ([int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else SET):
        for kind in ('handle','lid'):
            b = make(n, kind, sys.argv[2]=='print'); tiles.stl(b, f'{sys.argv[1]}/s{n}_{SET[n]}_{kind}.stl')
            print(n, SET[n], kind, 'tris', b.num_tri(), 'pieces', len(b.decompose()), np.round(b.bounding_box(),1), round(b.volume()/1000,1), flush=True)
