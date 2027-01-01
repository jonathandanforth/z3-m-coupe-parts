import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from fit import *
v=np.load('vup.npy'); g,_,_,_=unpack(v); m_=lambda a:a      # knob: x across (car's left/right), y front, z up
body=[(1100,62),(1200,100),(1300,180),(1370,255),(1490,480),(1500,600),(1490,720),(1450,880),(1380,1020),(1270,1130),(1130,1200),(980,1218),(545,850),(515,700),(512,600),(530,480),(900,60),(800,110),(1000,50)]
cap=[(740,410),(700,470),(655,560),(632,680),(640,780),(680,880),(750,980),(830,1050),(900,1085),(980,1100),(1080,1085),(1180,1030),(1260,940),(1320,820),(1345,700),(1340,600),(1310,520),(1270,455),(1215,395),(1130,335),(1010,303),(900,320),(810,360)]
CX,CY=1000.,795.
def P2(q,A): X=(A@rot(q[:3]).T)+q[3:6]; return np.c_[q[6]*X[:,0]/X[:,2]+CX,q[6]*X[:,1]/X[:,2]+CY]
L=rings(g); 
def edge(kx,ky,z): t=np.linspace(0,2*np.pi,48,endpoint=False); return L[-1]*[kx,ky,1]+[0,0,z]
def rr(q,full=0):
    G=hull([P2(q,l) for l in L[8:]]); a=sd(G,np.array(body,float)); e=SP(P2(q,edge(q[7],q[8],0))); b=sd(e,np.array(cap,float))
    return (a,b) if full else np.r_[a*.25,b*.5,(q[6]-2600)/600,(q[7]-.97)/.05,(q[8]-.97)/.05]
best=None
for rx in(np.pi-.3,np.pi,np.pi+.3,np.pi+.6):
    q0=np.r_[rx,0,0,0,0,130.,2600,.97,.97]; q0[5]=2600/21.3; c=np.array([[0,0,74.]])@rot(q0[:3]).T; q0[3:6]=[-.5,-3.5,2600/21.3]-c[0]*[1,1,1]
    s=least_squares(rr,q0,x_scale=[.05]*3+[2,2,5,200,.02,.02],diff_step=1e-5,loss='soft_l1',f_scale=2,max_nfev=80)
    if best is None or s.cost<best.cost: best=s
q=best.x; a,b=rr(q,1); print('pose',q.round(3),'body rms px',np.sqrt((a**2).mean()).round(1),'cap',np.sqrt((b**2).mean()).round(1)); np.save('topq.npy',q)
# rays onto the dome: height over the cap plane
R=rot(q[:3]); C=-R.T@q[3:6]; tip=np.tan(g['tip']); zc=g['z'][-1]; ax,ay=np.abs(L[-1][:,0]).max()*q[7],(np.ptp(L[-1][:,1])/2)*q[8]; yc=L[-1][:,1].mean(); H_=g['h']
def lift(u):
    d=R.T@np.array([(u[0]-CX)/q[6],(u[1]-CY)/q[6],1.]); h=H_
    for _ in range(8):
        # point where z = zc + y tan + h
        t=(zc+h-C[2]+C[1]*tip)/(d[2]-d[1]*tip); p=C+t*d; k=min(1,(p[0]/ax)**2+((p[1]-yc)/ay)**2); h=H_*(1-k)
    return p[0],p[1]-yc
for n,A in dict(R=[(742,490),(805,490),(742,577),(805,585)],one=[(900,500),(938,500),(918,594)],three=[(1043,515),(1103,515),(1073,605)],five=[(1193,523),(1248,523),(1217,614)],two=[(868,850),(922,850),(895,935)],four=[(1010,860),(1065,860),(1040,946)],Lb=[(771,600),(764,713),(799,713)],Rb=[(1217,637),(1207,747),(1160,742)],t1=[(919,612),(916,636)],t3=[(1069,624),(1066,648)],t2=[(906,806),(903,828)],t4=[(1051,818),(1048,842)],M=[(853,655),(905,655),(958,660),(1008,663),(1020,667),(1150,675),(1138,805),(945,790),(935,783),(885,780),(832,778),(783,772)],seams=[(740,400),(1322,388)],seams_out=[(645,262),(1400,305)]).items(): print(n,[tuple(np.round(lift(u),2).tolist()) for u in A])
print('cap half axes',ax.round(2),ay.round(2),'yc',yc.round(2))
