import tdcam2 as T,numpy as np
from tdcam2 import *
S3=lambda X,Y:(200+(X-45)/2.27,800+(Y-45)/2.27);S4=lambda X,Y:(1100+(X-90)/2.27,800+(Y-45)/2.27)
P.pop('condenser screw R');P.pop('condenser screw L')
P.update({'cover bolt mid':((-209,-257,716),(795.6,824)),'cover bolt right':((-80,-215,752),(938.8,787)),'oil filter bolt':((56,-168,718),(1114,734)),
'panel hole 1':((-201,-442,690),S3(1340,762)),'panel hole 2':((0,-447,690),S3(1953,777)),'panel hole 3':((157,-449,690),S4(423,790)),
'coolant cap':((-290,-303,740),S3(1088,285)),'plate slot R':((-168,-388,722),S3(1457,567)),'plate slot L':((170,-390,722),S4(452,590))})
T.N[:]=list(P);T.X=np.array([P[n][0] for n in N],float);T.U=np.array([P[n][1] for n in N])
if __name__=='__main__':
    A=list(range(len(N)))
    for nm,I,mo in(('all',A,''),('all',A,'k'),('all',A,'kc'),('no reservoir, strap L',[i for i in A if N[i] not in('reservoir cap','strap bolt L')],'kc'),('same',[i for i in A if N[i] not in('reservoir cap','strap bolt L')],'k')):
        b=None
        for f0,ey in((1072,1542),(850,1400),(1300,1750)):
            T.v0=np.load('work/camtd.npy').copy();T.v0[0]=f0;T.v0[6]=ey;c,v=fit(I,mo)
            if b is None or c<b[0]:b=(c,v)
        c,v=b;d=pj(v,T.X)-T.U;dist=np.linalg.norm(T.X-v[4:7],axis=1);mm=np.hypot(*d.T)*dist/v[0];print('--',nm,mo,round(c,1),v.round(3).tolist());print('  median',np.median(np.hypot(*d.T)).round(1),np.median(mm).round(1))
        if mo=='kc' or nm=='same':
            for n,a,b_ in zip(N,d,mm):print('  %-20s %6.1f %6.1f  %5.1f mm'%(n,*a,b_))
        if nm=='same':np.save('work/camtd3.npy',v)
    T.v0=np.load('work/camtd.npy').copy();b=None
    for f0,ey in((1072,1542),(850,1400),(1300,1750)):
        T.v0[0]=f0;T.v0[6]=ey;c,v=fit([i for i in A if N[i] not in('cover bolt mid','reservoir cap','strap bolt L')],'kc')
        if b is None or c<b[0]:b=(c,v)
    v=b[1];d=pj(v,T.X)-T.U;e=np.hypot(*d.T);print('final',b[0].round(),v.round(3).tolist(),np.median(e).round(1));np.save('work/camtd3.npy',v)
    for n,a in zip(N,d):print('  %-20s %6.1f %6.1f'%(n,*a))
