import sys; sys.argv=['x']
from gs6 import *
from scipy.optimize import least_squares as LS
def tri(name,px):
    def f(X,full=0):
        r=[]
        for k,p in px.items():
            a=CR[k]; M=np.array([a[3],1,1.]); e=prj(CB[k],(X*M)[None])[0]-np.array([p[0]/a[2]+a[0],p[1]/a[2]+a[1]]); r.append(e)
        return np.ravel(r)
    s=LS(f,np.array([785.,500,660])); J=np.linalg.inv(s.jac.T@s.jac); print(name,s.x.round(1),'+-',np.sqrt(np.diag(J)).round(1),'res px',s.fun.reshape(-1,2).round(1).tolist()); return s.x
for n in('bf','br','D','C','B','u1o','u1i','u2o','u2i','u3o','u3i','l1o','l2o','l3o','TL','BL','BR'):
    tri(n,{k:v[n] for k,v in CAR.items() if n in v})
# nose: the same material point is not the same silhouette point, so take points on the front curve at given heights instead
ny={'2670':(151,283),'2680':(136,240),'2840':(1650,500),'2879':(1771,235),'2891':(1837,160)}
tri('nose',ny)
