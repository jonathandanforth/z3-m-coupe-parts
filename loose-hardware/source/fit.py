import cv2,numpy as np,trimesh,sys,json
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as Ro
import cam
T=cam.solve(cam.T,1860);L=cam.solve(cam.L)
k=1.288
# name, photo, head/origin point (view px), tip point, heights, half crop, axis length sign
J=[('loose_slotted_knob','T',(945,1040),(833,1043),9,5,90),('loose_slotted_knob','T',(950,492),(1062,508),9,4,90),('loose_slotted_knob','L',(683,455),(668,322),2,24,110),
('loose_push_rivet_sleeve','T',(728,752),(728,815),6,5,55),('loose_push_rivet_sleeve','T',(720,1235),(720,1245),1,11,50),('loose_push_rivet_screw','T',(832,869),(757,868),4,2,55),('loose_push_rivet_screw','T',(258,1005),(225,1062),4,1,55),
('loose_storage_box_cap','T',(960,1290),(960,1290),0,-9,90),('loose_roller_cover_clip','L',(905,425),(900,500),15,3,75),('loose_plate_nut_m6','T',(545,1247),(545,1247),.3,-9,65),('loose_plate_nut_m6','T',(700,595),(700,595),5,10,65),
('loose_gold_trim_screw','T',(953,828),(864,782),6,1,75),('loose_gold_trim_screw','T',(474,1233),(418,1150),6,1,75),('loose_sheet_metal_nut','L',(1330,550),(1220,540),6,6,85),
('loose_grained_screw_cap','T',(735,1522),(735,1522),0,-9,55),('loose_black_pan_screw','T',(603,1455),(577,1357),5,1,75),('loose_black_washer_screw','T',(550,930),(447,865),7,1,80),
('loose_locknut_m6','L',(1375,430),(1355,410),3,5,55),('loose_locknut_m6','T',(755,922),(755,922),8,12,50),('loose_short_bolt_m5','L',(1125,262),(1126,210),5,15,60),('loose_short_bolt_m5','T',(785,1073),(790,1068),5,15,50),
('loose_blunt_gold_screw','T',(818,1283),(757,1256),4,1.5,55),('loose_tiny_screw','T',(523,1312),(478,1314),2.8,1.3,40),('loose_tiny_screw','T',(1036,1150),(990,1133),2.8,1.3,40)]
def ray(C,p,z):
    K,r,t=C[1:4];R=cv2.Rodrigues(r)[0];c=(-R.T@t).ravel();d=R.T@np.linalg.inv(K)@np.array([p[0]*k,p[1]*k,1.]);return c+d*(z-c[2])/d[2]
def mask(C,V,F,o,S,sc):
    p=cv2.projectPoints(V,C[2],C[3],C[1],None)[0][:,0];p=((p-o)*sc);m=np.zeros((S,S),np.uint8)
    q=np.round(p[F]*16).astype(np.int32)
    for t in q: cv2.fillConvexPoly(m,t,255,cv2.LINE_AA,4)
    return m
def place(V,rv,xy,s=1):
    W=Ro.from_rotvec(rv).apply(V*s);W[:,2]-=W[:,2].min();W[:,:2]+=xy;return W
def run(i,save=True):
    n,ph,h,t,zh,zt,hc=J[i];C=T if ph=='T' else L;m=trimesh.load(f'stl/{n}.stl');V,F=np.array(m.vertices),np.array(m.faces)
    ms=m.simplify_quadric_decimation(face_count=1500) if 0 else m
    im=C[0];o=np.array([(h[0]+t[0])/2-hc,(h[1]+t[1])/2-hc])*k;S0=int(2*hc*k);sc=2 if ph=='T' else 1.5;S=int(S0*sc)
    M=np.float32([[sc,0,-o[0]*sc],[0,sc,-o[1]*sc]]);a=cv2.warpAffine(im,M,(S,S),flags=cv2.INTER_CUBIC)
    A,B=ray(C,h,zh),ray(C,t,zt) ;ax=A-B if abs(zt-zh)>20 or h!=t else np.array([0,0,1. if zh>zt else -1.])
    if n=='loose_roller_cover_clip':ax=np.array([0,0,1.])
    ax/=np.linalg.norm(ax);R0=Ro.align_vectors([ax],[[0,0,1.]])[0]
    if n=='loose_sheet_metal_nut': # X along length, Z across gap, lies on its side
        ux=(B-A);ux[2]=0;ux/=np.linalg.norm(ux);R0=Ro.from_matrix(np.column_stack([ux,[0,0,1.],np.cross(ux,[0,0,1.])]))
    best=None
    rolls=np.arange(0,360,30 if 'locknut' in n or 'plate' in n else 45) if n not in('loose_sheet_metal_nut','loose_roller_cover_clip') else ([0,180] if 'sheet' in n else np.arange(0,360,30))
    def xy0(R):
        W=R.apply(V);return A[:2] if 1 else 0
    # mask from the first silhouette, then grabcut
    c0=[]
    for ro in rolls:
        R=R0*Ro.from_euler('z' if 'sheet' not in n else 'x',ro,degrees=True);c0.append((R.as_rotvec(),))
    gm=None
    for it in range(2):
        rs=c0 if it==0 else [(best[1][:3],)]
        if gm is None:
            u=np.zeros((S,S),np.uint8)
            for (rv,) in rs: u=np.maximum(u,mask(C,place(V,rv,A[:2]),F,o,S,sc))
        else: u=mask(C,place(V,best[1][:3],best[1][3:5]),F,o,S,sc)
        kd=int(13*sc);g=np.full((S,S),cv2.GC_BGD,np.uint8);g[cv2.dilate(u,np.ones((kd,kd)))>0]=cv2.GC_PR_BGD;g[u>128]=cv2.GC_PR_FGD
        e=cv2.erode(u,np.ones((int(7*sc),)*2));g[e>0]=cv2.GC_PR_FGD
        hs=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);gold=any(q in n for q in('gold','nut','bolt'))
        if not gold:
            g[(hs[...,2]<62)&(g!=0)]=cv2.GC_FGD; g[hs[...,2]>150]=cv2.GC_BGD if 'clip' not in n and ph=='T' else g[hs[...,2]>150]
        else: g[(hs[...,1]>105)&(g!=0)]=cv2.GC_FGD
        cv2.grabCut(a,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
        gm=np.where((g==1)|(g==3),255,0).astype(np.uint8);nl,lb,st,_=cv2.connectedComponentsWithStats(gm)
        if nl>1:
            ov=[(u[lb==j]>0).sum() for j in range(1,nl)];gm=np.where(lb==1+int(np.argmax(ov)),255,0).astype(np.uint8)
        near=cv2.dilate(u,np.ones((kd,kd)))>0
        f=gm.astype(float)/255
        def cost(p,s=1):
            q=mask(C,place(V,p[:3],p[3:5],s),F,o,S,sc).astype(float)/255;return 1-np.minimum(q,f).sum()/np.maximum(q,f).sum()
        for (rv,) in rs:
            x0=np.r_[rv,A[:2] if it==0 else best[1][3:5]]
            sx=np.vstack([x0]+[x0+np.eye(5)[j]*(.15 if j<3 else 1.0) for j in range(5)])
            r=minimize(cost,x0,method='Nelder-Mead',options=dict(initial_simplex=sx,maxfev=70 if it==0 else 220))
            if best is None or r.fun<best[0] or (it==1):best=(r.fun,r.x)
    p=best[1];rr=[(s,cost(p,s)) for s in np.arange(.9,1.11,.02)];r2=minimize(lambda q:cost(q[:5],q[5]),np.r_[p,1],method='Nelder-Mead',options=dict(initial_simplex=np.vstack([np.r_[p,1]]+[np.r_[p,1]+np.eye(6)[j]*[.05,.05,.05,.4,.4,.04][j] for j in range(6)]),maxfev=160))
    q=mask(C,place(V,p[:3],p[3:5]),F,o,S,sc)
    v=a.copy();cs,_=cv2.findContours((q>128).astype(np.uint8),cv2.RETR_TREE,cv2.CHAIN_APPROX_NONE);cv2.drawContours(v,cs,-1,(0,0,255),1)
    g2=a.copy();cs,_=cv2.findContours((gm>128).astype(np.uint8),cv2.RETR_TREE,cv2.CHAIN_APPROX_NONE);cv2.drawContours(g2,cs,-1,(0,200,0),1)
    v=cv2.resize(np.hstack([g2,v]),(960,480));cv2.putText(v,f'{i} {n[6:]} iou {1-best[0]:.3f} size x{r2.x[5]:.3f} ({1-r2.fun:.3f})',(6,20),0,.55,(255,0,255),2)
    cv2.imwrite(f'ov{i}.png',v);np.save(f'pose{i}.npy',p);print(i,n,ph,'iou',round(1-best[0],3),'best size',round(r2.x[5],3),round(1-r2.fun,3),flush=True)
if __name__=='__main__': run(int(sys.argv[1]))
