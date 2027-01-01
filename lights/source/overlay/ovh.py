from crops import *
c=lambda n:(255,0,255) if 'cover' in n else (0,255,0) if 'beam_lens' in n else (255,120,0) if 'turn_lens' in n else (0,255,255)
G=lamps('headlight',only=['beam_lens','turn_lens'])
G2=lamps('headlight',only=['headlight_cover']); G2=[g for g in G2 if 'floor' not in g[0]]; B=body(); mk=[(n,*mesh(CAR+n+'.stl')) for n in('f_side_marker_left','f_side_marker_right','side_repeater_left','side_repeater_right')]
import sys
for n in ('z17a','z17b','z49a','z49b','z50a','z50b','z23','z63'):
    p,im=cc(n); W,H=im.size; A=np.asarray(im).copy()
    for P,cr in ((B+G2+mk,None),(G,None)):
        ID,Z,N=render(p,P,W,H); e=edges(ID,Z,N,cr); e|=np.roll(e,1,0); C=np.array([(0,255,255)]+[(255,0,255) if 'marker' in q[0] or 'repeat' in q[0] else c(q[0]) for q in P],np.uint8); lo=np.maximum(ID,np.maximum(np.roll(ID,1,0),np.roll(ID,1,1))); A[e]=C[lo[e]]
    Image.fromarray(A).save(f'out/{n}.jpg',quality=88)
b=Image.new('RGB',(2420,3640))
for i,n in enumerate(('z17a','z17b','z49a','z49b','z50a','z50b','z23','z63')): b.paste(Image.open(f'out/{n}.jpg'),(i%2*1210,i//2*910))
b.resize((1815,2730)).save('out/h1.jpg',quality=88)
