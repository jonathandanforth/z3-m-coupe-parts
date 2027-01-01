from lib import *; import lib
lib.OUTDIR='work/w/hand/car'; n=sys.argv[1]; m=trimesh.load(f'work/w/hand/car/{n}_right.stl'); k=M(m)
for e in (0,.003,.006,.01,.015,.025,.04,.06,.09,.13):
    q=T(k.simplify(e)) if e else m
    if len(q.faces)<=9000: break
facet_step(q,n+'_right')
