import sys;sys.path.insert(0,'project/w/cad3')
import p3_v as W,numpy as np
a=[W.P2(-200+u,v,W.TL(86)-3.) for u,v in W.CL];b=[W.B(u,s,-3.) for u,s in W.CR]
print(np.round(a,1).tolist(),np.round(b,1).tolist())
print(np.round([W.F2,W.L,W.U2,W.O2],4).tolist())
