import numpy as np, json
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
S={1:(1800,1618),2:(1800,1418),3:(1800,1478)}
# world: u forward along the block, h up, w away from the block. names: P1 rear low, P2 front low, P3 front high, P4 rear high, P5 threaded ear
O={1:dict(P3b=(510,1197),P2b=(770,1216),P4b=(211,600),P5b=(150,476),T1=(1104,848),T2=(1513,424),T1o=(1237,872),T1n=(1072,962),T2o=(1637,430),T2n=(1490,538),A=(560,570),B=(672,740),D=(1220,235),E=(1322,328)),
   2:dict(P1=(472,828),P2=(1284,1042),P3=(1160,787),P4=(324,594),P5=(138,540),T1=(1433,664),T2=(1563,375),T1o=(1568,640),T1n=(1482,732),T2o=(1678,370),T2n=(1605,435),A=(797,433),B=(1055,487),D=(1197,283),E=(1362,307)),
   3:dict(T1x=(1175,735),T2x=(638,1030),T1nx=(1293,747),T1ox=(1175,868),T2nx=(768,1045),T2ox=(640,1163),F2=(1668,660),F1=(985,165))}
free=['T1','T2','T1o','T1n','T2o','T2n','A','B','D','E']
X0={k:(v[0],v[2],v[1]) for k,v in dict(T1=(100,-30,110),T2=(80,-50,190),T1o=(120,-30,120),T1n=(120,-30,95),T2o=(100,-50,200),T2n=(100,-50,180),A=(20,15,50),B=(60,15,50),D=(20,-10,170),E=(55,-10,170)).items()}
def unpack(x):
    k=0; cams={}
    for c in S: cams[c]=(x[k:k+3],x[k+3:k+6],np.exp(x[k+6])); k+=7
    P=dict(P1=np.r_[x[k],0,x[k+1]],P2=np.r_[x[k+2],0,x[k+3]],P3=np.r_[x[k+4],0,x[k+5]],P4=np.r_[x[k+6],0,x[k+7]],P5=np.r_[x[k+8],x[k+10],x[k+9]]); k+=11
    t=x[k]; te=x[k+1]; s=x[k+2]; k+=3
    for n in free: P[n]=x[k:k+3]; k+=3
    for n in('P2','P3','P4'): P[n+'b']=P[n]+[0,t,0]
    P['P5b']=np.r_[P['P5'][0],te,P['P5'][2]]
    n=np.cross(P['T1o']-P['T1n'],P['T1']-P['T1n']); n=n/np.linalg.norm(n); n=n if n[2]>0 else -n
    for q in('T1','T2','T1o','T1n','T2o','T2n'): P[q+'x']=P[q]-n*s
    P['F1']=x[k:k+3]; P['F2']=x[k+3:k+6]; k+=6
    return cams,P,n,(t,te,s),k
PP={1:np.zeros(2),2:np.zeros(2),3:np.zeros(2)}
def proj(cam,c,X):
    r,t,f=cam; q=Ro.from_rotvec(r).apply(np.atleast_2d(X))+t; W,H=S[c]; return np.c_[f*q[:,0]/q[:,2]+W/2+PP[c][0],f*q[:,1]/q[:,2]+H/2+PP[c][1]],q[:,2]
def res(x,full=False):
    cams,P,n,(t,te,s),k=unpack(x); r=[];nm=[]
    for c in S:
        for m,uv in O[c].items():
            p,z=proj(cams[c],c,P[m]); d=(p[0]-uv)/4; r+=list(d); nm.append((c,m,*(d*4).round(1)))
            r.append(max(0.,50-z[0]))
            
    R=np.array
    pri=[(P['P1'][0]-0)/.1,(P['P1'][2])/.1,(P['P3'][0]-90)/40,(P['P4'][0]-0)/40,(P['P3'][2]-P['P4'][2])/20,(t-14)/4,(te-12)/5,(P['P5'][1])/3,(s-13)/2]
    pri+=[(np.log(cams[c][2])-np.log(3000))/.5 for c in S]
    pri+=[((P['T1o']-P['T1n'])@(P['T2o']-P['T2n'])/np.linalg.norm(P['T1o']-P['T1n'])/np.linalg.norm(P['T2o']-P['T2n'])-1)*100]
    pri+=[(P['T2']-P['T1'])@n/3, (P['F1'][1])/3,(P['F2'][1])/3,(P['F1'][0]+15)/20,(P['F2'][0]-110)/20]
    return (r+pri) if not full else (nm,P,cams,n,(t,te,s))
def look(eye,tgt,up):
    z=np.array(tgt,float)-eye; z/=np.linalg.norm(z); x=np.cross(z,up); x/=np.linalg.norm(x); y=np.cross(z,x); R=np.stack([x,y,z]); return Ro.from_matrix(R).as_rotvec(),-R@np.array(eye,float)
best=None
rng=np.random.default_rng(0)
if __name__=='__main__':
    for tr in range(8):
        j=lambda s:rng.normal(0,s,3)
        # pic1: seen from above, outside/front; image right = +w, down = +u ; pic2: from the block side, slightly above ; pic3: from below
        c1=look(np.array([350,150,450])+j(60),(40,110,0),(-1,0,.3)); c2=look(np.array([150,-450,200])+j(60),(40,80,-5),(0,0,1)); c3=look(np.array([250,120,-450])+j(60),(40,110,-10),(-1,0,0))
        # handedness: world (u,h,w): u fwd, h up, w left -> right-handed? checked through the fit
        x0=np.r_[c1[0],c1[1],np.log(3000),c2[0],c2[1],np.log(3000),c3[0],c3[1],np.log(3000),0,0,90,0,90,45,0,45,-40,60,0,14,12,13,np.concatenate([X0[n] for n in free]),-15,0,-15,110,0,-15]
        try: s=least_squares(res,x0,loss='soft_l1',max_nfev=120)
        except Exception as e: continue
        if best is None or s.cost<best.cost: best=s; print(tr,round(s.cost,2))
    nm,P,cams,n,ts=res(best.x,True)
    for q in nm: print(*q)
    for m in P: print(m,np.round(P[m],1))
    print('n',n,'t te s',ts); [print(c,'f',cams[c][2],'eye',(-Ro.from_rotvec(cams[c][0]).inv().apply(cams[c][1])).round(0)) for c in cams]
    np.save('ba.npy',best.x)
