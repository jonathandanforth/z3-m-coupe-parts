"""Five photos together: the four shop photos of the bare front crossmember (xm6.py) and one photo from below of a complete car of the same type (camera start from the underbody thread).
Question: how far below the frame bolts does the middle of the crossmember hang? Heights: top of the frame bolts' sleeves = 264 (master)."""
import sys;src=open('xm4.py').read().split("if __name__")[0];exec(src)
SG=-1;K0=float(sys.argv[1]) if len(sys.argv)>1 else 4.;MODE=sys.argv[2] if len(sys.argv)>2 else 'all'
F0=float(sys.argv[3]) if len(sys.argv)>3 else 2170.;FS=float(sys.argv[4]) if len(sys.argv)>4 else 170.
p0=np.load('keep466/sol5_ball.npy');nS=len(p0)
# extra points: FB head of the front frame bolt, XO outer bolt of the X-brace plate, KR head of the rack bolt (z from here only)
RP={('H',1):(1047,203.5),('H0',1):(1361.5,156),('H',-1):(1703,155),('T',1):(932.5,129.5),('T',-1):(1772.5,66),('XO',1):(720.5,135.5),('XO',-1):(2055,28.5),('KR',1):(1073,300.5),('KR',-1):(1735,258),('FB',-1):(2545,130)}
E0=np.array([[221,62,-120],[117,-15,-110],[395,-68,-52]],float);EN=['XO','KR','FB']
c0=np.array([0.2701670152513252,-1.6454869816008497,2.5776926418716717,-216.83014894174735,619.2884792823558,-686.8688176859768-254,1352.2175415336899*2,0.0248,717.+0])
# underbody's principal point lies 502 px (of 1468) below the middle of the crop
c0[8]=(714/2+501.8)*2
def rproj(c,X):
    R=Ro.from_rotvec(c[:3]).as_matrix();q=(X-c[3:6])@R.T;a=q[:,0]/q[:,2];b=q[:,1]/q[:,2];s=1+c[7]*(a*a+b*b);return np.c_[1468+c[6]*a*s,c[8]+c[6]*b*s]
OFF=dict(H=0,H0=0,T=-9.5,XO=0,KR=0,FB=0)
def red(X,E,c,full=False):
    r=[]
    for (n,s),m in RP.items():
        x=(X[I[n]] if n in I else E[EN.index(n)]).copy();x[2]+=OFF[n];x[0]*=s;r.append(rproj(c,x[None])[0]-m)
    return np.array(r)
S=np.array([.1,.1,.1,100,100,100,300,.05,300])
def split(p):return p[:nS],p[nS:nS+9].reshape(3,3)*100,p[nS+9:]*S
def res(p):
    a,E,cr=split(p);X,c=unpack(a);x=lambda n:X[I[n]]
    pr=[x('H0')[0]/1.5,(x('H')[2]-x('H0')[2])/2,(x('T')[2]-x('H')[2])/5,(x('A')[2]-x('C')[2])/3]
    if MODE!='free':pr+=[(x('H')[0]-110)/3,(x('T')[0]-134)/3,(x('T')[1]-69)/5]
    for q,w in(('A','Ab'),('C','Cb')):pr+=[(x(q)[0]-x(w)[0])/2.5,(x(q)[1]-x(w)[1])/2.5,(x(w)[2]-x(q)[2]+50)/15]
    b=x('B');l=x('Bb');t=(b[2]-l[2]);pr+=[(t-35)/8]
    pr+=[(x('C')[0]-395)/1.5,(x('C')[1]+68)/1.5,(x('A')[0]-395)/1.5,(x('A')[1]-101)/1.5,(x('A')[2]-10)/1.5,(x('C')[2]-10)/1.5]
    pr+=[(c[k][6]-np.log(700))/.7 for k in ph]+list(((X-X0)/120).ravel())
    # red car
    pr+=[(E[2,0]-395)/2,(E[2,1]+68)/2,(E[1,0]-117)/3,(E[1,1]-x('K')[1])/6,(E[0,0]-221)/6,(E[0,2]-(x('T')[2]-9.5)-4)/5]
    if MODE=='seat':pr+=[(E[2,2]-(x('Cb')[2]-8))/4]
    pr+=[(cr[7]-.01)/.02,(cr[8]-714)/200,(cr[6]-F0)/FS]
    return np.r_[obs(X,c),red(X,E,cr).ravel()/K0,pr]
best=None
for f in(1,.85,1.2):
    c1=c0.copy();c1[6]*=f;p=np.r_[p0,E0.ravel()/100,c1/S]
    s=least_squares(res,p,loss='soft_l1',max_nfev=600,x_scale='jac')
    if best is None or s.cost<best.cost:best=s
s=best;a,E,cr=split(s.x);X,c=unpack(a);o=[];obs(X,c,o);sd=np.sqrt(np.diag(np.linalg.pinv(s.jac.T@s.jac)))
print(MODE,K0,'cost',round(s.cost,1),'f red',round(cr[6]),'cam',cr[3:6].round(),'cy',cr[8].round(),'k1',cr[7].round(3))
for n in('A','C','Cb','M1','M2','B','H0','H','T','K','SL'):print(f'{n:3s}',(X[I[n]]+[0,0,254]).round(1),'+-',sd[3*I[n]:3*I[n]+3].round(1))
for n,e,q in zip(EN,E,sd[nS:nS+9].reshape(3,3)*100):print(n,(e+[0,0,254]).round(1),'+-',q.round(1))
print('rms shop',{k:round(float(np.sqrt(np.mean([q[3]**2+q[4]**2 for q in o if q[0]==k]))),2) for k in ph});print('red px (raw)',{k:tuple(v) for k,v in zip(RP,red(X,E,cr).round(1).tolist())})
np.save('red7_%s.npy'%MODE,s.x)
