import json,trimesh,numpy as np,glob,itertools,manifold3d as m3
SH=np.array([0,-11,5.5]); man=json.load(open('fin/parts.json')); M=[]
def mf(m): m.merge_vertices(digits_vertex=4); x=m3.Manifold(m3.Mesh(m.vertices.astype('f4'),m.faces.astype('u4'))); return x if x.status()==m3.Error.NoError else None
for n,q in man.items():
    for i in range(q['n']):
        m=trimesh.load(f'fin/{n}.{i}.stl'); m.vertices+=SH; x=mf(m); M.append((n,i,m,x)); 
        if x is None or not m.is_watertight: print('not closed',n,i,m.is_watertight)
car=[(f[4:-4],trimesh.load(f)) for f in glob.glob('car/*.stl')]
A=np.vstack([m.bounds for _,_,m,_ in M]); lo,hi=A.min(0),A.max(0); print('dash bounds',lo.round(),hi.round())
near=[(n,mf(m)) for n,m in car if (m.bounds[0]<hi+60).all() and (m.bounds[1]>lo-60).all()]; print('car parts in range',[(n,x is not None) for n,x in near])
def hitb(a,b): p,q=a.bounding_box(),b.bounding_box(); return all(p[j]<q[j+3] and q[j]<p[j+3] for j in range(3))
for n,i,m,x in M:
    for c,y in near:
        if y is not None and hitb(x,y):
            v=(x^y).volume()
            if v>1: print('CAR overlap',n,i,c,round(v/1e3,2),'cm3')
for (a,i,_,x),(b,j,_,y) in itertools.combinations(M,2):
    if hitb(x,y):
        v=(x^y).volume()
        if v>20: print('overlap',a,i,b,j,round(v/1e3,2),'cm3')
ws=dict(near).get('Windshield'); 
if ws is not None: print('gap to windshield',min((round(x.min_gap(ws,60),1),n) for n,_,_,x in M)); 
for c in('Door_left','Door_glass_left','Body_side_roof_frame_left'):
    y=dict(near).get(c); print(c,None if y is None else min((round(x.min_gap(y,120),1),n) for n,_,_,x in M))
for n in('gauge_panel','console_body','radio','knee_panel','glove_box','steering_column_tube','column_cover_upper','steering_wheel_rim','a_pillar_trim','heater_dials','door_panel_upper'):
    y=mf(trimesh.load(f'interior/stl/{n}.stl'))
    if y is None: print('open',n); continue
    print(n,'gap',min((round(x.min_gap(y,120),1),a) for a,_,_,x in M),[(a,round((x^y).volume()/1e3,2)) for a,_,_,x in M if (x^y).volume()>20])
