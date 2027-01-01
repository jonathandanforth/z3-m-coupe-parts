exec(open('bar.py').read().split("def pose(")[0])
HX=[d((985,185),(1130,195),(1174,300),(1105,388),(965,365),(906,275)),d((560,585),(690,612),(724,730),(637,806),(492,782),(466,672))]
stud=d((1045,260),(591,675)); PC=d((203,725),(978,42),(572,1062)); FR=d((1340,302),(1000,545),(1060,620),(745,870))  # inboard front edge/side
hexr=lambda z_,x:np.c_[np.full(180,x),874+7.3*np.cos(T),z_+7.3*np.sin(T)]
ho=7.4
def run(rb,sp=(10,100),nutaf=1.,f0=None,pr_=True):
    P0=p0.copy(); 
    def g(v,full=0):
        q=P0+np.r_[v[:3]*.02,v[3:6]*10,v[6]*40]; s,L,W1,W2,h1=v[7:12]*[3,5,3,3,1]+[34,65.5,15.5,13.6,7.4]; X,Y,zl,zh,ro=v[12:17]*[10,10,10,10,1]+[750,848,412,435,rb+1]
        e=[]
        for i,zz in enumerate((423+s/2,423-s/2)): e+=[near(pr(q,hexr(zz,F-h1+1.5)),HX[i])/2.5,(pr(q,np.array([[F-h1-2.8,874,zz]]))[0]-stud[i])/1.5]
        K=np.array([(F,874+W2,423-L/2),(F,874+W2,423+L/2),(F,874-W1,423-L/2)]); e.append((pr(q,K)-PC).ravel()/2)
        o=np.r_[near(pr(q,ring(X,Y,rb,zl)),bore),near(pr(q,ring(X,Y,ro,zh)),top),near(pr(q,ring(X,Y,ro,zl)),lo)]
        if full: cam=R.from_rotvec(q[:3]).inv().apply(-q[3:6])+[740,1385,560]; return [np.abs(np.r_[tuple(e)]).max(),o.max()],(s,L,W1,W2,h1),(X,Y,zl,zh,ro),cam
        return np.r_[tuple(e)+(o,v[:3]*1.146/sp[0],v[3:6]*10/sp[1],v[6],v[7:12]*[1,1,1,1,1])]
    b=min((LS(g,np.r_[np.zeros(12),x,0,0,0,0]) for x in(-3,0)),key=lambda q:q.cost); J=np.linalg.pinv(b.jac.T@b.jac); a=g(b.x,1)
    print('rb',rb,'cost',round(b.cost,1),'max',np.round(a[0],1),'s L W1 W2 h',np.round(a[1],1),'X Y zl zh ro',np.round(a[2],1),'sd',(np.sqrt(np.diag(J))[12:17]*[10,10,10,10,1]).round(1),'cam',a[3].round(),'turn',np.linalg.norm(b.x[:3]*1.146).round(1))
for sp in((3,40),(20,300)):
    for rb in(5.05,6,7,7.5,8,8.5): run(rb,sp)
