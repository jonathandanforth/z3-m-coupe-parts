"""Inner face of the windshield, carried on past its lower edge, as z(x,y) in car axes. Built from the glass mesh."""
import numpy as np,trimesh
B='m-coupe-master/body-update-2026-12-27/'
from scipy.interpolate import interp1d
w=trimesh.load(B+'windshield.stl')
LOW=np.array([[0,633,903],[200,644,893],[400,689,872],[480,718,860],[560,752,844],[630,792,831],[676,830,828]],float)
_X=np.linspace(0,665,134); _A=[]
for x in _X:   # lower 60 mm of each section: line through the under side
    v=w.section(plane_origin=[x+.01,0,0],plane_normal=[1,0,0]).vertices; y0=v[:,1].min(); s=[]
    for y in np.linspace(y0+15,y0+75,9):
        r=w.ray.intersects_location([[x+.01,y,0]],[[0,0,1]])[0]
        if len(r): s.append((y,r[:,2].min()))
    s=np.array(s); k,c=np.polyfit(s[:,0],s[:,1],1); _A.append((k,c,abs(np.polyval((k,c),s[:,0])-s[:,1]).max(),y0))
_A=np.array(_A); K=interp1d(_X,_A[:,0],fill_value='extrapolate'); Cc=interp1d(_X,_A[:,1],fill_value='extrapolate')
def air(P):   # distance under the inner face, square to it, positive = clear
    P=np.asarray(P,float); x=np.abs(P[:,0]); k=K(x); dx=1.; gx=((K(x+dx)*P[:,1]+Cc(x+dx))-(K(x-dx)*P[:,1]+Cc(x-dx)))/2; return (k*P[:,1]+Cc(x)-P[:,2])/np.sqrt(1+k*k+gx*gx)
if __name__=='__main__':
    for i in range(0,134,10): print(_X[i].round(),_A[i].round(3))
    import json,manifold3d as m3
    man=json.load(open('fin/parts.json'))
    def mf(m): m.merge_vertices(digits_vertex=4); return m3.Manifold(m3.Mesh(m.vertices.astype('f4'),m.faces.astype('u4')))
    body=[(n,s,mf(trimesh.load(B+n+'.stl').apply_transform(np.diag([s,1,1,1.])) )) for n in('windshield','pillar_frame','hood','windshield_seal','door','door_glass_front','fender_tip','door_seal') for s in(1,-1)]
    for n,s,b in body: 
        if b.volume()<0 or b.status()!=m3.Error.NoError: print('bad',n,s,b.status(),b.volume())
    for n,q in man.items():
        for i in range(q['n']):
            m=trimesh.load(f'fin/{n}.{i}.stl'); v=m.vertices; f=v[v[:,1]<900]; f=f[np.abs(f[:,0])<665]
            x=mf(m); o=[]
            if len(f):
                a=air(f); j=a.argmin(); 
                if a[j]<8: o.append(f'air {a[j]:.1f} at {f[j].round(0)}')
            for bn,s,b in body:
                g=x.min_gap(b,12)
                if g<3: o.append((bn,s,round(g,1),round((x^b).volume()/1e3,2)))
            if o: print(n,i,o)
