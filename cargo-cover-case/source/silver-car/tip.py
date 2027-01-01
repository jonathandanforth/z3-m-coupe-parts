from ov import *
v=np.load('v1.npy');s=6
N='project/w/case/out/cargo_cover_case'
ms=[(N+n+'.stl',c) for n,c in [('','#b0b0b0'),('_end_left','#c8c8d8'),('_end_right','#c8c8d8'),('_bracket_left','#606060'),('_bracket_right','#606060')]]
import sys
if len(sys.argv)>1: N=sys.argv[1];ms=[(f.replace('project/w/case/out/cargo_cover_case',N),c) for f,c in ms]
G=ren(v,ms,s);ph=np.clip(cv2.resize(cv2.imread('p1.png'),None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC).astype(float)*1.5+15,0,255).astype('u1')
L=lambda a:a[250*s:340*s,525*s:665*s];R=lambda a:a[285*s:375*s,1375*s:1515*s]
cv2.imwrite('tip.png',np.concatenate([np.concatenate([L(ph),R(ph)],1),np.concatenate([L(G),R(G)],1)],0))
