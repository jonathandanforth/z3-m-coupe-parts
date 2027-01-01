import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('whfit.py').read().split("F={}; f(np.zeros(6),F)")[0])
q=np.c_[(V-c)@np.cross(ax,[0,0,1.])/np.linalg.norm(np.cross(ax,[0,0,1.])),(V-c)@np.cross(np.cross(ax,[0,0,1.]),ax)/np.linalg.norm(np.cross(ax,[0,0,1.])),(V-c)@ax]
h=ConvexHull(q[:,:2]).vertices; A_=np.c_[2*q[h,:2],np.ones(len(h))]; s0=np.linalg.lstsq(A_,(q[h,:2]**2).sum(1),rcond=None)[0]; Rm=np.sqrt(s0[2]+s0[0]**2+s0[1]**2); e1=np.cross(ax,[0,0,1.]); e1/=np.linalg.norm(e1); e2=np.cross(e1,ax); C0_=c+e1*s0[0]+e2*s0[1]; rr2=np.hypot(q[:,0]-s0[0],q[:,1]-s0[1]); print('mesh circle R out',Rm.round(1),'rms',np.std(rr2[h]).round(2),'in',np.percentile(rr2,1).round(1),'thick',np.ptp(q[:,2]).round(1),'mid plane',((q[:,2].max()+q[:,2].min())/2).round(1),'centre',C0_.round(1))
mid=C0_+ax*(q[:,2].max()+q[:,2].min())/2; print('rim mid centre',mid.round(1))
th=np.linspace(0,2*np.pi,91)[:-1]; ph=np.linspace(0,2*np.pi,19)[:-1]; TH,PH=[a.ravel() for a in np.meshgrid(th,ph)]
def torus(y): # y: center offset 3, axis tilt 2, Rout, r
    n=ax+y[3]*e1+y[4]*e2; n/=np.linalg.norm(n); a=e1-n*(e1@n); a/=np.linalg.norm(a); b=np.cross(n,a); R,r=y[5]-y[6],y[6]; return mid+y[:3]+np.outer((R+r*np.cos(PH))*np.cos(TH),a)+np.outer((R+r*np.cos(PH))*np.sin(TH),b)+np.outer(r*np.sin(PH),n),n
def g(y,F=None,use=None,WT=WT):
    X,n=torus(y); R=[]
    for k,z in W.items():
        if use and k not in use: continue
        p=prj(k,X); h=p[ConvexHull(p).vertices]; h=np.vstack([h,h[:1]]); d=np.linalg.norm(dline(h,z),axis=1)*np.array([cv2.pointPolygonTest(h.astype(np.float32),(float(a),float(b)),False) for a,b in z])
        if F is not None: F[k]=d
        R.append(d*WT[k])
    return np.concatenate(R)
r0=np.ptp(q[:,2])/2
if __name__=='__main__':
    for use in(['0446'],['0484'],['0469'],['0434'],None,['0446','0484'],['0469','0434'],['0446','0484','0469','0434']):
        o=least_squares(lambda y:np.r_[g(y,None,use),(y[5]-Rm)/3,(y[6]-r0)/2,y[:3]/30],np.r_[np.zeros(5),Rm,r0],x_scale=[3]*3+[.02]*2+[3,1],loss='soft_l1',f_scale=2); y=o.x; X,n=torus(y); F={}; g(y,F); print(use or 'all','n',n.round(3),'turn',round(np.degrees(np.arctan2(n[0],n[1])),2),'tilt',round(np.degrees(np.arcsin(n[2])),2),'move',y[:3].round(1),'R r',y[5:].round(1),{k:round(float(np.sqrt((d**2).mean())),1) for k,d in F.items()})
