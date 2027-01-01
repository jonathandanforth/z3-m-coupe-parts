from efit import *
e=np.load('efit.npz'); import efit as EF
EF.LT,EF.LB,EF.ZT=float(e['LT']),float(e['LB']),e['ZT']; cE=e['c']; E_=lambda y,z:Ef(y,z,cE)
YD=np.array([390.,440,490,540,590,640,680,715,750]); K_=3.
# q: zU0,zU1 | zL0,zL1 | front line (y at z=670, slope) | diagonal (y at z=637, angle) | wU,wU1,wU2, wL,wL1, wF,wD | k0 (4) k1 (3) k2 (3)
q0=np.r_[699.5,0,625.5,0,394,-.25,424,.9, 5,2,0,6,0,8,9, -4,3,0,0, 1.,0,0, 3.,0,0]
def H(y,z,q,full=0):
    u=(y-565)/250; sg=lambda v:v
    wU,wL=np.maximum(q[8]+q[9]*u+q[10]*u*u,1.5),np.maximum(q[11]+q[12]*u,1.5)
    sU=(q[0]+q[1]*u-z)/wU; sL=(z-(q[2]+q[3]*u))/wL
    nf=np.hypot(1,q[5]); sF=((y-q[4])-q[5]*(z-670))/nf/abs(q[13])
    cd,sd=np.cos(q[7]),np.sin(q[7]); sD=((y-q[6])*cd+(z-637)*sd)/abs(q[14])
    A=np.stack([sU,sL,sF,sD]); s=-np.log(np.exp(-K_*np.clip(A,-8,8)).sum(0))/K_+.0
    h=1-np.exp(-np.maximum(s,0)**2.2); return (h,s) if full else h
Y0_,Y1_=650.,765.
def fade(y): t=np.clip((y-Y0_)/(Y1_-Y0_),0,1); return 1-t**3*(10-15*t+6*t*t)
def Kf(y,z,q): u=(y-540)/150; w=(z-659)/35; return q[15]+q[16]*u+q[17]*u*u+q[18]*u**3+(q[19]+q[20]*u+q[21]*u*u)*w+(q[22]+q[23]*u+q[24]*u*u)*w*w
def Ff(y,z,q):
    y,z=np.asarray(y,float),np.asarray(z,float); e_=E_(y,z); return e_-np.maximum(e_-Kf(y,z,q),0)*fade(y)*H(y,z,q)
PUf=PU[(PU[:,2]>663)][::3]; PLf=PL[(PL[:,2]<652)][::3]; GG=np.vstack([o[k][::4] for k in('G1','G2','G3')]); LG=np.array([(ref(479)-3.,479,650),(ref(484)-2,484,642),(ref(492)+1,492,634),(ref(555)-3,555,645),(ref(622)+1,622,646)])
CTf=CT[(CT[:,1]>405)&(CT[:,1]<690)][::6]; CLf=CL[(CL[:,1]>440)&(CL[:,1]<700)][::6]
def rh(q,full=0):
    r=[(Ff(D[:,1],D[:,2],q)+ref(D[:,1])-D[:,0]) for D in(PUf,PLf,GG,LG,CTf,CLf)]
    if full: return r
    _,sU=H(PUf[:,1],PUf[:,2],q,1); _,sL=H(PLf[:,1],PLf[:,2],q,1)
    g=(Ff(CTf[:,1],CTf[:,2]+.5,q)-Ff(CTf[:,1],CTf[:,2]-.5,q)); gl=(Ff(CLf[:,1],CLf[:,2]+.5,q)-Ff(CLf[:,1],CLf[:,2]-.5,q))
    return np.concatenate([r[0]/1.,r[1]/1.,r[2]/1.5,r[3]/2,r[4]/.8,r[5]/1,(sU-.75)/.3,(sL-.75)/.3,g/1.,gl/1.,(q-q0)[:15]/np.array([2,2,2,2,5,.3,8,.4,2,3,3,2,2,2,3]),q[16:]/6])
if __name__=='__main__':
    s=least_squares(rh,q0,loss='soft_l1'); q=s.x; np.save('hfit.npy',q); print(round(s.cost,1),q.round(2).tolist())
    for n_,a in zip('PU PL G LG CT CL'.split(),rh(q,1)): print(n_,a.round(1).tolist())
    for y in(400,430,480,540,600,660,720): print(y,[round(float(Ff(y,zz,q)),1) for zz in(620,624,628,632,637,642,650,657,665,675,685,690,694,697,700,703)])
