src=open('stepA.py').read().replace("import sys,time; W=sys.argv[1]; sys.argv=['x']","import sys,time; W='none'; sys.argv=['x']"); exec(src)
g=left.buffer(4.5).difference(left.buffer(-3)).intersection(shapely.box(-400,795,0,1072)).difference(lidpoly.buffer(14.5)); g=max(getattr(g,'geoms',[g]),key=lambda q:q.area)
g2=g; b=rd('project/dash/s61/dash_body.step')
from build123d import *
lip=sheet(-2.9,-5.2,g2); print('lip',Compound(lip).volume/1e3 if not isinstance(lip,Compound) else lip.volume/1e3)
f=boo(BRepAlgoAPI_Fuse,b,lip); print(f.IsNull()); out(f,'dash_body_lip','dash_body')
