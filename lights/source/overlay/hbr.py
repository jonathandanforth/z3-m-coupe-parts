"write render cameras for the back photos (hl/1 left; hl/2 right, mirrored) as rv-style text"
import sys; sys.path[:0]=['work/ov','work/w']
from crops import *
C=pickle.load(open('work/ov/hb4.pkl','rb'))[0]
for i,(n,s,W,H) in enumerate((('b1',1,2048,922),('b2',-1,2048,922))):
    p=C[9*i:9*i+9]; R=Ro.from_rotvec(p[:3]).as_matrix(); d=np.array([(W/2-p[7])/p[6],(H/2-p[8])/p[6],1])@R; d/=np.linalg.norm(d); u=-R[1]; c=p[3:6]; m=np.array([s,1,1]); f=lambda a:'('+','.join(f'{x:.5f}' for x in a)+')'; g=c+d*300; open(f'work/w/v_{n}.txt','w').write(' '.join(map(str,(f(c*m),f(g*m),f(u*m),p[6]/W*36,W,H,s)))+'\n')
