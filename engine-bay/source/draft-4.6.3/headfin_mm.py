import numpy as np,manifold3d as M
def mm(t):
    g=M.Manifold()
    for b in t.split(only_watertight=False):
        q=M.Mesh(np.asarray(b.vertices,'f4'),np.asarray(b.faces,'u4'));q.merge();k=M.Manifold(q)
        if k.status()==M.Error.NoError:g=g+(k if k.volume()>0 else M.Manifold())
    return g
