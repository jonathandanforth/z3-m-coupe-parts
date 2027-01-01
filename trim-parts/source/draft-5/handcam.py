import sys; sys.argv=['joint4.py','.3']; import joint8 as J, numpy as np, json
x=np.load('joint10a.npy'); N=J.N; X=x[J.iX:-15].reshape(-1,3); w39=x[-15:-8]; Ro=J.Ro; cam={}
F=J.fun(x,True)
def put(v,R,C,f,cx,cy,fit,**k): cam['09%d'%v]=dict(C=np.round(C,2).tolist(),R=np.round(R,6).tolist(),f=round(float(f),1),cx=cx,cy=cy,k=k.pop('k',0.0),**k,fit=fit)
for i,v in enumerate(J.V):
    q=x[7*i:7*i+7]; R=Ro.from_rotvec(q[:3]).as_matrix(); n=sum(v in J.OB[k] for k in N); e=np.sqrt(np.mean((F[v]*2.5)**2)*2); put(v,R,-R.T@q[3:6],np.exp(q[6]),*((724.5,1288.) if v==54 else (1288.,724.5)),'%.1f px on %d points'%(e,n)+(' (portrait, 1449 x 2576)' if v==54 else ''))
rt=lambda w,c:(Ro.from_rotvec(np.radians(w[:3])).as_matrix()@np.array(c['R']),np.array(c['C'])+w[3:6])
for v,i_ in((41,J.i41),(46,J.i46)): w=x[i_]; c=J.c41.J0['09%d'%v]; put(v,*rt(w,c),c['f']*(1+w[6]),c['cx'],c['cy'],'flap, sill arm, square cap, tie-downs')
c=J.c48; put(48,*rt(x[J.i48],c),c['f'],1288.,724.5,'about 1 px on 34 points of the sill pads',k4=c['k4'],k6=c['k6'])
c=J.C39; put(39,*rt(w39,c),c['f']*(1+w39[6]),c['cx'],c['cy'],'your camera, turned %.1f degrees and moved %.0f mm so the flap, its label and the tie-down fit'%(np.linalg.norm(w39[:3]),np.linalg.norm(w39[3:6])),k=c['k'])
def P(v,X_):
    c=cam['09%d'%v]; q=(np.atleast_2d(X_)-c['C'])@np.array(c['R']).T; a,b=q[:,0]/q[:,2],q[:,1]/q[:,2]; r2=a*a+b*b; s=1+c['k']*r2+c.get('k4',0)*r2**2+c.get('k6',0)*r2**3; return np.c_[a*s*c['f']+c['cx'],b*s*c['f']+c['cy']]
T=np.array([[-500,2760,500.],[-470,2750,600]])
if __name__=='__main__':
    for v in(49,50,51,54,41,48): print(v,np.abs(P(v,T)-J.pj(v,x,T)).max().round(2),end=' ')
    print(39,np.abs(P(39,T)-J.p39(T,w39)).max().round(2),46,np.abs(P(46,T*[-1,1,1])-J.p46(T*[-1,1,1],x[J.i46])).max().round(2)); print('41',cam['0941']); print('46',cam['0946']['C'],cam['0946']['f'])
    al={'sq':'bracket, upper clip','fk':'bracket, lower clip','LTL':'kit front label, top front corner','LTR':'kit front label, top rear corner','LBL':'kit front label, low front corner','LBR':'kit front label, low rear corner','pin':'kit base plate, front inner corner','ptip':'kit base plate, rear tip'}
    keep=[n for n in N if n in al or n in J.Q or n in('turn hole','tail hole','sill corner','rail joint')]
    pts={al.get(n,n):dict(car_mm=X[N.index(n)].round(1).tolist(),pixels={'09%d'%v:np.round(o,1).tolist() for v,o in J.OB[n].items()}) for n in keep}
    d=dict(note='Right rear corner, third solve, 2027-01-01, trim thread. Near and far pieces of ten photos in one solve, with the anchors of right-rear-corner-anchors.json in it. Replaces right-rear-corner.json and right-rear-corner-2.json. Key: 0941 was taken zoomed in a little, focal length about 1268 px (0946: about 1120). Formats as before: car mm, this corner at -X; q = R @ (P - C); a = qx/qz, b = qy/qz; r2 = a*a+b*b; s = 1 + k*r2 + k4*r2**2 + k6*r2**3; u = a*s*f + cx; v = b*s*f + cy. One sigma: about 6 mm in X, 3 mm in Y, 4 mm in Z for the whole set; 1 to 2 mm between neighbors; sizes 1.5 %.',
     image_size=[2576,1449],cameras=cam,points=pts)
    json.dump(d,open('overlay-check/cameras/right-rear-corner-3.json','w'),indent=1)
