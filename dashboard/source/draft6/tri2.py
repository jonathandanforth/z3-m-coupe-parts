exec(open('crest.py').read().split("Q=dict")[0]); 
import cv2
exec("def ray(c,px):"+open('crest.py').read().split("def ray(c,px):")[1].split("def dens")[0])
M=[trimesh.load(f'n6/{n}.stl') for n in ('passenger_cover','airbag_lid','window_outlet_right')]; m=trimesh.util.concatenate(M)
P=dict(outlet_TL=((889,207),(868,255)),outlet_BLi=((902,246),(880,303)),outlet_tip=((990,244),(1003,298)),outlet_top=((905,204),(890,251)),A_bl=((767,261),(695,325)),G_br=((836,262),(785,325)),S_tl=((772,244),(704,304)),S_tr=((836,244),(788,304)),pillar=((1008,172),(1045,200)),endcorner=((1067,200),(1132,245)),venthousing_TL=((893,280),(855,350)),lid_TRcorner=((850,175),(827,212)),lid_BR=((850,277),(795,350)))
for n,(a,b) in P.items():
    o1,d1=ray(C['sj'],a); o2,d2=ray(C['qx'],b); A=np.array([d1,-d2]).T; t=np.linalg.lstsq(A,o2-o1,rcond=None)[0]; p=o1+d1*t[0]; q=o2+d2*t[1]; x=(p+q)/2
    l,_,_=m.ray.intersects_location([[x[0],x[1],1000]],[[0,0,-1.]]); print(f'{n:15s}',x.round(0),'gap',np.linalg.norm(p-q).round(1),'surface z',l[:,2].max().round(0) if len(l) else None)
o=trimesh.load('n6/window_outlet_right.stl'); print(o.bounds.round(0).tolist())
v=o.vertices; print('outlet hull corners', [v[i].round(0).tolist() for i in (v[:,0].argmin(),v[:,0].argmax(),v[:,1].argmin(),v[:,1].argmax(),v[:,2].argmax())])
g=trimesh.load('m-coupe-master/body-current-2026-12-29/windshield.stl')
for Y in (740,780,800,820,840,860,880,900): print(Y,[ (lambda l: round(float(l[:,2].min())) if len(l) else None)(g.ray.intersects_location([[x,Y,0]],[[0,0,1.]])[0]) for x in (-150,-250,-350,-450,-500,-550,-600,-630)])
