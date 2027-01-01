exec(open('wheel2.py').read().split("def res(q")[0])
import glob
def fit(c,O,q0):
    def f(q,full=0):
        h=proj(c,pose(q,rs)); H=h[ConvexHull(h).vertices]; seg=np.roll(H,-1,0)-H; r=[]
        for p in O:
            t=np.clip(((p-H)*seg).sum(1)/(seg**2).sum(1),0,1); d=H+seg*t[:,None]-p; r+=list(d[np.linalg.norm(d,axis=1).argmin()])
        return np.r_[r,q*[.02,.02,.02,.5,.5,3]]
    return least_squares(f,q0,x_scale=[5,5,5,1,1,2],diff_step=1e-2).x
def onplane(c,q,px,ref):  # photo pixel -> wheel coords on plane through ref (perp. axis)
    R=pose(q,np.array([rc,rc+ex,rc+up,rc+ax])); o,a,b,n=R[0],R[1]-R[0],R[2]-R[0],R[3]-R[0]; p0=pose(q,[ref])[0]
    g=least_squares(lambda t:proj(c,(p0+a*t[0]+b*t[1])[None])[0]-px,[0,0]).x; return g
for lab,c,qf,pt in (('sw',pickle.load(open('work/ov/sw_left_k0.pkl','rb')),'work/ov/wheel_sw_left_k0.pkl',dict(badge=(942,526),mplate=(937.5,998),ringtop=(942,405),ringbot=(942,641),badgeL=(870,526),badgeR=(1015,526),mL=(909,998),mR=(966,998),mT=(937,982),mB=(937,1014))),('dv',C['dv'],'work/ov/wheel.pkl',dict(badge=(630.5,497),mplate=(608.5,771)))):
    q=pickle.load(open(qf,'rb')); k=1.024 if lab=='sw' else 1
    print(lab,'pose',q.round(1))
    for n,p in pt.items():
        ref=ms if n.startswith('m') else bs; print('  ',n,'dx,dup vs model centre',onplane(c,q,np.array(p)*k,ref).round(1))
for n in ('badge','m_plate','badge_letters','airbag'):
    m=trimesh.load(S+n+'.stl'); v=m.vertices+WH-rc; print(n,'size x',np.ptp(v@ex).round(1),'up',np.ptp(v@up).round(1),'ax',np.ptp(v@ax).round(1))
print('badge-M centre distance model',((bs-ms)@up).round(1))
