import space,numpy as np,manifold3d as M
B=M.Manifold.cube((455,240,190)).translate((-660,800,515))
o=space.load()
for n,(m,_) in o.items():
    try: c=m^B
    except Exception as e: continue
    if c.volume()>5: b=c.bounding_box(); print(n,[round(v) for v in b],round(c.volume()/1000,1))
