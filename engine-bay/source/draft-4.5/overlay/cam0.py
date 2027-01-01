from cws import *
U0=dict(zip(C,[(3183.4,883.8),(2725.3,685.7),(2277.7,591.4),(1741,549.5),(1328.6,555),(840,622),(476,720),(135,910)]))
U5=dict(zip(C,[(151.5,126.5),(331.5,257),(530,345),(796,420),(1024,461),(1321.5,479),(1579,461),(1847,392)]))
if __name__=='__main__':
    P=[(n,*U0[n],*C[n],1,1) for n in C]+[('wiper hole L',233,662,601,656,776,1,0)]
    for f0,e in((2600,(0,1500,2000)),(3000,(0,1300,2300))):p=solve(P,(1756,596.5),f0,e,(0,640,800),sig=3,fs=.15);print()
    np.save('cam0.npy',p);ortho(p,'web/w0.png','web/o0.png',box=(-720,420,720,840),c=(1756,596.5));p=np.load('cam5.npy');ortho(p,'web/w5.png','web/o5.png',box=(-720,420,720,840),c=(1024,593.5))
    a=plan(np.load('cam0.npy'),list(U0.values()),(1756,596.5));b=plan(p,list(U5.values()),(1024,593.5))
    for n,q,w in zip(C,a,b):print('%-12s'%n,'scan',C[n][:2].round(1),'photo front',w[:2].round(1),'photo rear',q[:2].round(1))
    for y in range(480,831,30):print(y,base(y,[0,200,400,600,680]).round(1))
