import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
z=np.load('/home/user/w/car_old.npz');v=z['v'];from trimesh import Trimesh
n=Trimesh(v,z['f'],process=False).vertex_normals
def S(x,y,r=5,q=50):
    h=np.hypot(v[:,0]-x,v[:,1]-y);r=max(r,np.sort(h[(n[:,2]>.3)])[5]+.1);k=(h<r)&(n[:,2]>.3);zz=v[k,2];zz=zz[zz>zz.max()-25];return np.array([x,y,np.percentile(zz,q)])
P0=dict(stopb=S(252,-500,8,70),grom=S(243,-575,30,60),hole=S(290,-590,32,60),plug=S(244,-538,6,50),shole=S(136,-491,4),nutF=S(487,-60,4),nutO=S(551,36,4),nutI=S(428,37,4),tow=S(487,10,48,60),rbolt=S(660,-307,6,60),cap=S(48,-212,5,60),vent=S(150,-434,6),pad=S(387,-442,5,80),knob2=S(658,-255,12,60))
P0['nutF'][:2]=487,-48;P0['nutO'][:2]=537,36;P0['nutI'][:2]=440,37

pic={}
def ph(c,**k):pic[c]={a:np.array(b,float) for a,b in k.items()}
ph('103',nutO_R=(277,281),nutI_R=(367,296),nutF_R=(285,316),tow_R=(308,295),nutI=(1157,275),nutO=(1257.5,250.5),nutF=(1246,292),tow=(1219.6,268),stopb_R=(347.5,752),stopb=(1157.5,755),grom_R=(361.5,898.5),grom=(1141.5,908.5),hole_R=(282.5,923.5),hole=(1227.5,936),plug_R=(371,835),plug=(1133.5,843),shole=(972.5,744),mid=(741.5,743),kn_R=(535,851),kn=(955,855),vent_R=(512.5,671),vent=(974,670),pad=(1322,672),cap=(815,457),rbolt_R=(49,567.5),knob2_R=(61,513))
ph('104',nutO_R=(240,410.5),nutI_R=(336,430),nutF_R=(279,450),tow_R=(285,424.5),nutI=(1220,432),nutO=(1316,411),nutF=(1280,452),tow=(1271.5,426),stopb_R=(486,766.5),stopb=(1081.5,769),grom_R=(493.5,876.5),grom=(1073.5,880),hole_R=(436.5,888.5),hole=(1130,891.5),plug_R=(494.5,837.5),plug=(1071,840),shole=(952.5,766),mid=(783.5,765.5),kn_R=(632.5,828.5),kn=(934,830),pad=(1227.5,742.5),cap=(846,594),rbolt_R=(75,683.5),rbolt=(1490,684),knob2_R=(73.5,636),knob2=(1481,637))
ph('105',nutF=(435,738.6),nutI=(602,674),nutO=(597,828.6),tow=(544,734),nutF_R=(577,88),nutO_R=(638.3,83.8),nutI_R=(635.4,123),tow_R=(616,92),cap=(351,338))
ph('107',nutI_R=(700.4,631.4),nutF_R=(812.4,672),nutO_R=(683.6,732),tow_R=(732.6,668),nutO=(745.5,161),nutI=(746.5,194),nutF=(797.7,168),tow=(763,169))
C=list(pic);K=list(P0);nk=len(K);sc=1500/2
def cam(q,X):
    Y=(X-q[4:7])@Ro.from_rotvec(q[1:4]).as_matrix().T;u=Y[:,:2]/Y[:,2:];r=(u**2).sum(1,keepdims=True);return u*(1+q[7]*r)*q[0]*1000+[750,562]+q[8:10]*100
def init(eye,tgt,f):
    eye=np.array(eye,float);d=np.array(tgt)-eye;d/=np.linalg.norm(d);r=np.cross(d,[0,0,1]);r/=np.linalg.norm(r);dn=np.cross(d,r);return np.r_[f,Ro.from_matrix(np.array([r,dn,d])).as_rotvec(),eye,0,0,0]
Q0=[init((0,-1100,1600),(0,-150,700),1.1),init((0,-1900,1500),(0,-200,700),1.8),init((1000,250,1400),(200,150,700),1.1),init((-1000,100,1300),(-200,50,700),1.1)]
nc=10
def unpack(p):
    q=p[:4*nc].reshape(4,nc);cx,yaw,rol=p[4*nc:4*nc+3];d=p[4*nc+3:4*nc+3+3*nk].reshape(nk,3);kn=p[4*nc+3+3*nk:][:3];mz=p[4*nc+3+3*nk+3:][:2]
    N=np.array([1,yaw,rol]);N=N/np.linalg.norm(N);X={k:P0[k]+d[i]*5 for i,k in enumerate(K)};X['kn']=kn*100
    ref=lambda a:a-2*((a-[cx*100,-200,700])@N)*N
    for k in list(X):X[k+'_R']=ref(X[k])
    m=np.array([0,mz[0]*100,mz[1]*100]);m=m-((m-[cx*100,-200,700])@N)/N[0]*np.array([1,0,0]);X['mid']=m
    return q,(cx*100,yaw,rol),d,X
def F(p):
    q,_,d,X=unpack(p);e=[]
    for i,c in enumerate(C):
        ks=list(pic[c]);e.append(((cam(q[i],np.array([X[k] for k in ks]))-np.array([pic[c][k] for k in ks]))/2.5).ravel())
        e.append([q[i][7]*8,*(q[i][8:10]*(1 if c!='104' else .3))])
    return np.concatenate(e+[d.ravel()*(5/6)])
if __name__=='__main__':
    p=np.r_[np.concatenate(Q0),0,0,0,np.zeros(3*nk),1.5,-5.3,6.7,-4.9,6.9]
    for fs in(30,5,2):r=least_squares(F,p,loss='soft_l1',f_scale=fs,x_scale='jac',max_nfev=300);p=r.x;print(fs,r.cost)
    q,m,d,X=unpack(p);print('mirror cx %.1f yaw %.2f deg roll %.2f deg'%(m[0],np.degrees(m[1]),np.degrees(m[2])))
    for i,c in enumerate(C):
        ks=list(pic[c]);e=np.linalg.norm(cam(q[i],np.array([X[k] for k in ks]))-np.array([pic[c][k] for k in ks]),axis=1);print(c,'f',q[i][0].round(3),'eye',q[i][4:7].round(),'k',q[i][7:].round(3),'med',np.median(e).round(1),{k:round(a,1) for k,a in zip(ks,e) if a>4})
    print({k:(d[i]*5).round(1).tolist() for i,k in enumerate(K)});print('knob',X['kn'].round(1),'mid',X['mid'].round(1));np.save('ba.npy',p)
