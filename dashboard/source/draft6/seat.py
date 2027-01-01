from ov import *
from scipy.optimize import least_squares
S={n:trimesh.load(f'fin/{n}.0.stl') for n in('dash_body','center_vent')}
b=S['dash_body'].vertices; b=b[abs(b[:,0])<60]; v=S['center_vent'].vertices; v=v[abs(v[:,0])<85]; v=v[v[:,1]>1095]
obs={'7812':(155.6,220.8,692+877*1.0185/3,692+1182*1.0185/3),'7813':(140.9,219.2,619+866*1.3125/3,619+1172*1.3125/3)}
def mvp(P,th,dz): c,s=np.cos(np.radians(th)),np.sin(np.radians(th)); y=P[:,1]-1100; z=P[:,2]-800; return np.c_[P[:,0],1100+y*c-z*s,800+y*s+z*c+dz]
for k in obs:
    def r(p): B=pj(k,mvp(b,*p))[:,1].min(); T=pj(k,mvp(v,*p))[:,1]; return [B-obs[k][0],T.min()-obs[k][1]]
    s=least_squares(r,[1,0],diff_step=.05); w=pj(k,np.array([[93.,1104,778],[-93,1104,778]]))[:,0]; print(k,'tilt',s.x[0].round(2),'dz',s.x[1].round(1),'start',np.round(r([0,0]),1),'end',np.round(s.fun,2),'window width model/real px',(w[1]-w[0]).round(1),round(obs[k][3]-obs[k][2],1),'centre',w.mean().round(1),(obs[k][2]+obs[k][3])/2)
