"""scale of the scan: tape measure in the photos (true mm) against scan depth from the same camera"""
from pick import *
from scipy.optimize import least_squares
fb=dict(zip([31,30,29,28,27,26,25,24,23,22,21,20,19,12,11,10,9,8,7,6,5,4,3,2],[20.2,61.3,103.9,145.9,187.9,230.5,272.2,313.4,354.8,396.5,438.5,479.7,520.9,810.4,851.8,893.2,935,977,1019.2,1061.2,1104.1,1146.7,1189.5,1233.2]))
an={3:1105.4,4:1152.9,5:1201.1,6:1249.3,7:1297.5,8:1345,9:1393.2,10:1440.4,11:1487.9,12:1534.6,13:1581.8,14:1629.6,15:1677.5,16:1725,17:1772.1,18:1819.3,19:1866.4,20:1913.9,21:1960.7,22:2007.5,23:2054.6,24:2100.4,25:2145.7,26:2191,27:2236.4,28:2281.4}
fr={38:404.7,37:464.7,36:520.7,35:575.5,34:628.2,33:679.6,32:728.6,31:775.7,30:821.6,29:864.8,28:906.4,27:945,26:983.6,25:1020.4,24:1056.9,23:1091.6,22:1125,21:1157.1,20:1188,19:1219.3,18:1248.5,17:1276.7,16:1304.2,15:1330.7,14:1357.3,13:1382.6,12:1407,11:1431.4,10:1456.3}
T={'fb':{c:(x,1402.5) for c,x in fb.items()},'an':{c:(np.interp(v,[1152.9,1629.6,2281.4],[1039.3,1015,982]),v) for c,v in an.items()},'fr':{c:(np.interp(v,[404.7,821.6,1188,1456.3],[858.3,861.6,861,863.4]),v) for c,v in fr.items()}}
def solve(k,deg=3):
    c=np.array(sorted(T[k]));uv=np.array([T[k][i] for i in c]);C,d=ray(k,uv);R,t,f=cam(k);dc=d@R.T;s=c*10.;q=(s-s.mean())/150
    P=lambda a,s=s,dc=dc:dc*(np.polyval(a,(s-c.mean()*10)/150)*100)[:,None]
    def F(a):
        X=P(a);L=np.linalg.norm(np.diff(X,axis=0),axis=1);g=np.diff(s);return np.r_[(L-g)/np.sqrt(g/10),a[:-1]*.02]
    a=np.zeros(deg+1);a[-1]=4.5;a[-2]=.3 if k=='fr' else 0;r=least_squares(F,a,loss='soft_l1',f_scale=.15);X=P(r.x);r0=r.fun[:len(s)-1]
    J=r.jac;cov=np.linalg.inv(J.T@J)*np.mean(r0**2);return s,uv,X,C,R,r.x,np.sqrt(np.mean(r0**2)),cov,c.mean()*10
if __name__=='__main__':
    for k in T:
        for deg in(1,2,3):
            s,uv,X,C,R,a,e,cov,m=solve(k,deg);z=X[:,2];b=np.array([((0-m)/150)**i for i in range(deg,-1,-1)]);z0=b@a*100
            print(k,deg,'rms %.2f'%e,'depth first %.1f mid %.1f last %.1f'%(z[0],z[len(z)//2],z[-1]),'hook depth %.1f +- %.1f'%(z0,100*np.sqrt(b@cov@b)))
    print('--- with the tape width')
    # tape edges at places along it: width in photo pixels is proportional to 1/depth
    W={'fb':[(31.5,122.4),(18,121.5),(12.25,120.7),(.6,122.3)],
       'an':None,'fr':None}
