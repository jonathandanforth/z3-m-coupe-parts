from way2_h import *
for p in('trim','plain','trim_solid','plain_solid'):
    t=M(f'out/{p}.stl');print(p,[round((t.rotate((a,0,0)).translate((0,2.5,5+u))^C).volume(),1) for a,u in((25,0),(25,3),(25,6),(25,10),(25,15),(25,20),(25,28),(25,40))])
