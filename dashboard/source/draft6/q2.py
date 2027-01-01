exec(open('pad61.py').read())
N={n:trimesh.load(f'n6/{n}.stl') for n in ('passenger_cover','airbag_lid','airbag_lid_frame','dash_body')}; N['old cover']=T('passenger_cover'); N['old lid']=T('airbag_lid')
for x in (-300,-380,-430):
    ys=np.arange(ylow(x)-24,ylow(x)+40,4.); print(x,'low edge',ylow(x))
    print('  S1',S1(np.c_[0*ys+x,ys]).round(1).tolist()); print('  S ',S(np.c_[0*ys+x,ys]).round(1).tolist())
    for n,m in N.items():
        l,ri,_=m.ray.intersects_location(np.c_[0*ys+x,ys,0*ys+1000],np.tile([0,0,-1.],(len(ys),1))); print('  ',n,[round(float(l[ri==i][:,2].max()),1) if (ri==i).any() else None for i in range(len(ys))])
