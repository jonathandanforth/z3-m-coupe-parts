"""tie-down eyes: shape and place solved from 0946 (better camera) and 0948 together"""
import numpy as np,json
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
import tri2
C46=json.load(open('cams4.json'))['cameras']['0946']
def pr(v,P):
    if v!='0946': return tri2.proj(v,P)
    c=C46; q=(np.atleast_2d(P).astype(float)-c['C'])@np.array(c['R']).T; a,b=q[:,0]/q[:,2],q[:,1]/q[:,2]; r=a*a+b*b; k=1+c['k']*r+c.get('k4',0)*r**2; return np.c_[a*k*c['f']+c['cx'],b*k*c['f']+c['cy']]
def crop(o,k,pts): return [(o[0]+x/k,o[1]+y/k) for x,y in pts]
# name: [('L',model point a, model point b, photo points on that line)], [('P', model point, photo point)]   s: + = toward the rear for side cups, toward the car's left for the middle one
F={('L','0948'):((2110,1110),6,dict(A=[(535,160),(265,860)],R=[(620,125),(850,260)],T=[(960,660),(865,900)],F=[(300,950),(560,1110)],lbR=(575,280),lbF=(362,822),lt=[(815,590),(700,890)],sbR=(600,460),sbF=(470,775),sdR=(690,490),sdF=(565,815))),
('L','0946'):((1610,700),6,dict(A=[(160,510),(1000,725)],x1=[(110,390),(220,240)],T=[(720,140),(1170,265)],x2=[(1290,440),(1150,680)],lb1=(300,465),lb2=(975,635),lt=[(600,240),(1000,345)],sb1=(475,430),sb2=(895,545),sd1=(520,360),sd2=(935,435))),
('R','0948'):((270,1110),6,dict(A=[(545,160),(825,840)],R=[(200,310),(450,150)],T=[(110,660),(200,900)],F=[(480,1130),(770,970)],lbR=(500,315),lbF=(715,820),lt=[(250,610),(365,890)],sbR=(470,455),sbF=(585,770),sdR=(390,500),sdF=(500,790))),
('M','0948'):((1170,400),7,dict(A=[(280,332),(1180,332)],T=[(440,115),(900,105)],r=[(1215,220),(1203,310)],l=[(88,220),(115,310)],lbl=(310,297),lbr=(1012,294),lt=[(400,178),(900,166)],sbl=(440,272),sbr=(880,268)))}
X=np.array([pr('0946',[450,2620,510])[0],pr('0946',[460,2660,510])[0]]); rear46='2' if X[1,0]>X[0,0] else '1'; print('0946 rear end is',rear46,X)
X=pr('0948',[[30,3005,515],[-30,3005,515]]); leftis='r' if X[0,0]>X[1,0] else 'l'; print('0948 left is',leftis)
sh0=np.array([36.,32.7,46.9,24.5,6.5,22.3,38.3,13.3,19.,24.,-6.,0.])
def shape(s):
    B0,B1,T,L0,q0,L1,q1,S,r0,rd,dd,lp=s
    e=lambda a,h,d=0.: (np.array([d,a,h]),np.array([d,-a,h]))
    return dict(a=e(B0,0),t=e(B1,T),lb=e(L0,q0,lp),lt=e(L1,q1,lp),sb=e(S,r0,lp),sd=e(S,rd,lp+dd))
def pose(p,k): # rows: outward normal (into the trunk), s, h
    yaw,til,rol=p[3:6]; 
    b={'L':np.array([[-1,0,0],[0,1,0],[0,0,1.]]),'R':np.array([[1,0,0],[0,1,0],[0,0,1.]]),'M':np.array([[0,-1,0],[1,0,0],[0,0,1.]])}[k]
    Rz=Ro.from_euler('z',yaw,degrees=True).as_matrix(); return p[:3],Rz,til,rol,b
def W(P,p,k):
    o,Rz,til,rol,b=pose(p,k); q=Ro.from_euler('YX',[til,rol],degrees=True).as_matrix()@np.asarray(P).T     # tilt about s, roll about the normal
    return (Rz@(b.T@q)).T+o
def res(x,full=False):
    s=x[:12]; G=shape(s); out=[]; lab=[]
    for i,k in enumerate('LRM'):
        p=x[12+6*i:18+6*i]
        for v in('0948','0946'):
            if (k,v) not in F: continue
            o,z,D=F[k,v]; D={n:crop(o,z,q if isinstance(q,list) else [q]) for n,q in D.items()}
            J={n:pr(v,W(np.array(g),p,k)) for n,g in G.items()}   # index 0 = +s, 1 = -s
            plus={'0948':'R','0946':rear46}[v] if k!='M' else leftis; 
            def line(a,b,q,n):
                d=b-a; u=np.array([-d[1],d[0]])/np.linalg.norm(d)
                for g in q: out.append((np.array(g)-a)@u); lab.append((k,v,n))
            def pt(a,q,n): out.extend(np.array(q[0])-a); lab.extend([(k,v,n)]*2)
            line(*J['a'],D['A'],'A'); line(*J['t'],D['T'],'T'); line(*J['lt'],D['lt'],'lt')
            ends={'0948':('R','F'),'0946':('1','2')}[v] if k!='M' else ('l','r')
            for e in ends:
                j=0 if e==plus else 1; sn=e if k=='M' or v=='0948' else 'x'+e
                line(J['a'][j],J['t'][j],D[sn],'side'+e); pt(J['lb'][j],D['lb'+e],'lb'+e); pt(J['sb'][j],D['sb'+e],'sb'+e)
                if 'sd'+e in D: pt(J['sd'][j],D['sd'+e],'sd'+e)
    pL,pR,pM=x[12:18],x[18:24],x[24:30]
    pri=np.r_[(pL[0]+pR[0])/2.,(pL[1]-pR[1])/2.,(pL[2]-pR[2])/1.5,(pL[3]+pR[3])/2,(pL[4]-pR[4])/2,(pL[5]+pR[5])/2, pM[0]/4,pM[3]/2,pM[5]/2, (s[11]-0)/1.,(s[0]-s[1]-3.4)/3,(s[3]-s[5]-2.2)/1.]
    if full: return np.array(out),lab
    return np.r_[np.array(out),pri]
import sys
x0=np.r_[sh0,[448,2635,490.5,-10,5,0],[-448,2635,490.5,10,5,0],[0,2998,497,0,5,0]]
def run(fix=None):
    f=(lambda x:res(x)) if fix is None else (lambda x:np.r_[res(x),fix(x)])
    r=least_squares(f,x0,loss='soft_l1',f_scale=2.,x_scale=np.r_[np.ones(12)*3,np.tile([8,8,8,5,5,5],3)],max_nfev=400); return r
if __name__=='__main__':
    up=lambda x:np.array([(x[16])/1.,(x[22])/1.,(x[28])/3.])
    sh=lambda x:np.array([(x[0]-37.2)/.1,(x[1]-34.5)/.1,(x[2]-45.2)/.1,(x[12]-448.3)/.1,(x[16])/.5,(x[22])/.5])
    for name,fix in(('1 M-12',lambda x:np.r_[sh(x),(x[28]+12)/.3]),('2 M-6',lambda x:np.r_[sh(x),(x[28]+6)/.3]),('3 M0',lambda x:np.r_[sh(x),(x[28])/.3])):
        r=run(fix); o,l=res(r.x,True); print(name,'rms',np.sqrt((o**2).mean()).round(2),'max',abs(o).max().round(1)); print(' shape',dict(zip('B0 B1 T L0 q0 L1 q1 S r0 rd dd lp'.split(),r.x[:12].round(1)))); 
        for i,k in enumerate('LRM'): print(' ',k,r.x[12+6*i:18+6*i].round(1))
        print('  M only',np.sqrt(np.mean([b*b for a,b in zip(l,o) if a[0]=='M'])).round(2)); print({a:round(float(b),1) for a,b in zip(['/'.join(q) for q in l],o) if abs(b)>2})
        np.save(f'work/cup_{name[:2]}.npy',r.x)
