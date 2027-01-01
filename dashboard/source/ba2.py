import sys,ba; from ba import *
HW=float(sys.argv[1]) if len(sys.argv)>1 else 669; f0['D']=(1000,250)
iv=names.index('v_to'); KC=np.array([0,1140,602.])
def res2(p,det=False):
    s=p[-1]; q,X=split(p[:-1]); r=[];D=[]
    for n,x in zip(names,X):
        for k,(u,v,sg) in P[n].items():
            y=x*[-1,1,1] if len(k)>1 and k[1]=='L' else x; e=pj(q[k[0]],y,k[0])[0]-(u,v); r+=list(e/sg); D.append((n,k,e.round(1)))
    for n,(x,m) in KN.items():
        for k,(u,v,sg) in m.items(): e=pj(q[k],KC+(np.array(x)-KC)*s,k)[0]-(u,v); r+=list(e/sg); D.append((n,k,e.round(1)))
    for k in cams: r.append((q[k][6]-f0[k][0])/f0[k][1])
    r+=list(((X-X0)/80).ravel()); r.append((X[iv,0]+HW)/4); r.append((s-1)/.03); return D if det else np.array(r)
if __name__=='__main__':
    camA=np.r_[cv2.Rodrigues(Rc@np.linalg.inv(M[:3,:3]/np.cbrt(np.linalg.det(M[:3,:3]))))[0].ravel(),fin(CA)[0],1612]
    p0=np.r_[camA,look((-450,1800,900),(-450,1000,730)),1150,look((-500,1500,850),(-500,1000,730)),950,look((0,1750,850),(0,1100,680)),1000,X0.ravel(),1]
    r=least_squares(res2,p0,loss='soft_l1',x_scale=np.r_[np.tile(np.r_[[.1]*3,[50]*3,100],4),np.full(3*N,10.),.02],max_nfev=4000); q,X=split(r.x[:-1]); np.save('ba2.npy',r.x)
    print('halfwidth',HW,'cost',round(r.cost,1),'panel scale',round(r.x[-1],3),'f',[round(q[k][6]) for k in cams],'D cam',q['D'][3:6].round())
    for n,x,y in zip(names,X,X0): print(f'{n:7s}',y.round(0),x.round(0),(x-y).round(0))
    print([ (a,b,c.tolist()) for a,b,c in res2(r.x,True) if abs(c).max()>7])
