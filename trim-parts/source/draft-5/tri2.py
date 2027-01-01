import json,numpy as np
C=json.load(open('overlay-check/cameras/right-rear-corner-3.json'))['cameras']
def ray(v,p):
    c=C[v]; a0,b0=(p[0]-c['cx'])/c['f'],(p[1]-c['cy'])/c['f']; a,b=a0,b0
    for _ in range(30): r=a*a+b*b; s=1+c['k']*r+c.get('k4',0)*r*r+c.get('k6',0)*r**3; a,b=a0/s,b0/s
    d=np.array([a,b,1.])@np.array(c['R']); return np.array(c['C']),d/np.linalg.norm(d)
def proj(v,P):
    c=C[v]; q=(np.atleast_2d(P).astype(float)-c['C'])@np.array(c['R']).T; a,b=q[:,0]/q[:,2],q[:,1]/q[:,2]; r=a*a+b*b; k=1+c['k']*r+c.get('k4',0)*r**2+c.get('k6',0)*r**3; return np.c_[a*k*c['f']+c['cx'],b*k*c['f']+c['cy']]
def tri(*vp):
    M=np.zeros((3,3)); b=np.zeros(3)
    for v,p in vp: o,d=ray(v,p); Q=np.eye(3)-np.outer(d,d); M+=Q; b+=Q@o
    P=np.linalg.solve(M,b); return P.round(1),[float(np.linalg.norm(proj(v,P)[0]-p).round(1)) for v,p in vp]
def onz(v,p,z): o,d=ray(v,p); return (o+d*(z-o[2])/d[2])
if __name__=='__main__':
    print({k:C[k].get('fit') for k in('0946','0948')}); print('C46',C['0946']['C'],C['0946']['f'])
    for n,a,b in(('recess far wall top, rear',(1073,609),(2438,641)),('same, front',(1163,609),(2433,722)),('lower hl rear',(1075,632),(2408,641)),('lower hl front',(1162,632),(2403,719)),
      ('bar rear',(995,678),(2352,568)),('bar front',(1018,678),(2350,590))): print(n,tri(('0946',a),('0948',b)))
    s46=[(1040,621),(1066,652),(1018,720),(1235,711),(1337,711),(1345,804),(1126,831),(1158,837),(1220,654),(972,714),(980,838)]; s48=[(2239,580),(2344,621),(2298,627),(2298,790),(2368,780),(2293,885),(2203,919),(2168,917),(2350,578)]
    for a in s46:
        r=sorted((max(tri(('0946',a),('0948',b))[1]),b,tri(('0946',a),('0948',b))[0].tolist()) for b in s48); print(a,[x for x in r if x[0]<6 and 420<x[2][2]<500])
