exec(open('bar2.py').read().split("for sp in")[0])
def ray(q,u):
    Ri=R.from_rotvec(q[:3]).inv(); c=Ri.apply(-q[3:6])+[740,1385,560]; w=Ri.apply(np.r_[(u-CC['h'])/q[6],1.]); return c,w
def go(sp,fix,f=None):
    def g(v,full=0):
        q=p0+np.r_[v[:3]*.02,v[3:6]*10,v[6]*40]; s,L,W1,W2,h1=v[7:12]*[3,5,3,3,1]*fix+[34,65.5,15.5,13.6,7.4]; e=[]
        for i,zz in enumerate((423+s/2,423-s/2)): e+=[near(pr(q,hexr(zz,F-h1+1.5)),HX[i])/2.5,(pr(q,np.array([[F-h1-2.8,874,zz]]))[0]-stud[i])/1.5]
        K=np.array([(F,874+W2,423-L/2),(F,874+W2,423+L/2),(F,874-W1,423-L/2)]); e.append((pr(q,K)-PC).ravel()/2)
        # leaf and plate are square: lower front corner of the leaf under the plate, line of the plate's front side foot
        e.append((pr(q,np.array([(F+9.9,874-W1,423-L/2+1)]))[0]-d((640,1080))[0])/3)
        return (q,W1,np.r_[tuple(e)]) if full else np.r_[tuple(e)+(v[:3]*1.146/sp[0],v[3:6]*10/sp[1],v[6],v[7:12]*.7)]
    b=LS(g,np.zeros(12)); q,W1,e=g(b.x,1)
    c,w=ray(q,d((1078,687))[0]); t=(874-W1-c[1])/w[1]; A=c+w*t   # leaf front edge where the neck leaves it (X should read 776 to 786)
    cc,ww=ray(q,d((1195,680))[0]); out=[]
    for X in(776,782,786):
        t=(X-c[0])/w[0]; A2=c+w*t; z_=A2[2]; P=cc+ww*(z_-cc[2])/ww[2]; 
        c3,w3=ray(q,d((1440,895))[0]); T3=c3+w3*(z_-c3[2])/w3[2]
        m=[cc_+ww_*(z_-cc_[2])/ww_[2] for cc_,ww_ in(ray(q,d(k)[0]) for k in((1073,605),(1313,760),(1130,560),(1280,798)))]; dia=[np.hypot(*(m[0]-m[1])[:2]),np.hypot(*(m[2]-m[3])[:2])]
        out.append((X,A2[1:].round(1).tolist(),'pin',P[:2].round(1).tolist(),'bore dia',np.round(dia,1).tolist(),'tail end',T3[:2].round(1).tolist()))
    print('prior',sp,'cost',b.cost.round(1),'px max',np.abs(e).max().round(1),'f',q[6].round(),'cam',ray(q,np.zeros(2))[0].round(),'plate',(b.x[7:12]*[3,5,3,3,1]*fix+[34,65.5,15.5,13.6,7.4]).round(1)); [print('   ',*o) for o in out]
for sp in((2,20),(5,60),(20,300)):
    for fix in(1,0): go(sp,fix)
print('=====')
def pose2(sp,fix):
    global g
    def g(v,full=0):
        q=p0+np.r_[v[:3]*.02,v[3:6]*10,v[6]*40]; s,L,W1,W2,h1=v[7:12]*[3,5,3,3,1]*fix+[34,65.5,15.5,13.6,7.4]; e=[]
        for i,zz in enumerate((423+s/2,423-s/2)): e+=[near(pr(q,hexr(zz,F-h1+1.5)),HX[i])/2.5,(pr(q,np.array([[F-h1-2.8,874,zz]]))[0]-stud[i])/1.5]
        K=np.array([(F,874+W2,423-L/2),(F,874+W2,423+L/2),(F,874-W1,423-L/2)]); e.append((pr(q,K)-PC).ravel()/2); e.append((pr(q,np.array([(F+9.9,874-W1,423-L/2+1)]))[0]-d((640,1080))[0])/3)
        return np.r_[tuple(e)+(v[:3]*1.146/sp[0],v[3:6]*10/sp[1],v[6],v[7:12]*.7)]
    v=LS(g,np.zeros(12)).x; return p0+np.r_[v[:3]*.02,v[3:6]*10,v[6]*40]
for sp,fix in(((5,60),1),((20,300),1),((5,60),0)):
    q=pose2(sp,fix)
    for X in(767,770,773):
        h=lambda v:np.r_[near(pr(q,ring(X,v[0],v[1],v[2])),bore),near(pr(q,ring(X,v[0],v[3],v[4])),top[:4]),near(pr(q,ring(X,v[0],v[3],v[2])),lo)]
        b=LS(h,[851,8.6,428,10,451]); print(sp,fix,X,'Y rb zl ro zh',b.x.round(1),'px',h(b.x).round(1).tolist())
q=pose2((5,60),1); P2=np.r_[q]; np.save('edge/pose_h.npy',q)
print('#####')
for sp,fix in(((5,60),1),((20,300),1)):
    q=pose2(sp,fix)
    for X,Y in((769,851.5),(755,846),(747,870)):
        h=lambda v:near(pr(q,ring(X,Y,v[0],v[1])),bore); b=min((LS(h,[8.7,z0]) for z0 in(415,430,445)),key=lambda r:r.cost); print(sp,(X,Y),'bore miss px rms',np.sqrt((h(b.x)**2).mean()).round(1),'best r,z',b.x.round(1))
