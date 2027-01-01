exec(open('swcam3.py').read().split("c0=pickle")[0])
ca=pickle.load(open('work/ov/sw_left_all.pkl','rb')).copy(); ca[9]=0
def ray(c,px):
    d=np.array([(px[0]-c[7])/c[6],(px[1]-c[8])/c[6],1.]); d=d@Ro.from_rotvec(c[:3]).as_matrix(); return c[3:6],d/np.linalg.norm(d)
chk=proj(ca,np.array([ca[3:6]+ray(ca,(1811,411))[1]*500]));print('chk',chk)
best=None
for n in ('passenger_cover','airbag_lid','airbag_lid_frame','driver_cover','dash_body'):
    m=trimesh.load(f'n6/{n}.stl')
    for px in ((1811,411),(1814,413),(1983,425)):
        o,d=ray(ca,px); l,_,_=m.ray.intersects_location([o],[d]); 
        if len(l): l=l[np.linalg.norm(l-o,axis=1).argmin()]; print(n,px,l.round(1),np.linalg.norm(l-o).round())
