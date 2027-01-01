from cws import *
p0=np.load('cam0.npy');p5=np.load('cam5.npy');c0=(1756,596.5);c5=(1024,593.5)
def tri(a5,a0):
    o1,d1=ray(p5,a5,c5);o2,d2=ray(p0,a0,c0);d1=d1[0]/np.linalg.norm(d1[0]);d2=d2[0]/np.linalg.norm(d2[0]);n=np.cross(d1,d2);A=np.c_[d1,-d2,n];s=np.linalg.solve(A,o2-o1);return (o1+d1*s[0]+o2+d2*s[1])/2,abs(s[2])*np.linalg.norm(n)
if __name__=='__main__':
    T={'drain':((1019,652),(1346.7,256)),'tray hole L':((927.4,657.9),(1523.8,221)),'tray hole R':((873.7,647.4),(1621.9,217)),'wiper L':((1777,556),(233,662)),'wiper small':((1787,594.7),(219,609.5)),'end L front':((1902,661),(76,515)),'end R tip':((83,8),(3374,1093)),'end R front':((83,347),(3367,436)),'tip R':((720,495),(1895,407.6)),'tip L':((1093.7,561),(1214,425))}
    from cam0 import U0,U5
    for n in C:T['clip '+n]=(U5[n],U0[n])
    for n,(a,b) in T.items():
        q,g=tri(a,b);print('%-18s'%n,q.round(1),'gap %.1f'%g,'surface',float(zb(np.clip(q[0],-690,690),np.clip(q[1],480,830)).round(1)),'scan',C[n[5:]].round(0) if n[5:] in C else '')
