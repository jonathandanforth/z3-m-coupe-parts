exec(open("curves.py").read().split("\nif __name__")[0])
c=np.load('curves.npz')
for g,web in(('R',['h1','h2','h3','h4','w','n']),('F',['a','b','c','d','h','m'])):
    W=np.array([S[si[(g,k)]] for k in web]); wc=c[g+'_web'][10:235:12]
    Q=np.r_[W,wc]; A=np.c_[Q[:,0],Q[:,1],np.ones(len(Q))]; co,*_=np.linalg.lstsq(A,Q[:,2],rcond=None); print(g,'plane',co.round(3),'resid',(Q[:,2]-A@co).round(0).astype(int))
    n=np.r_[co[:2],-1]; n/=np.linalg.norm(n); dep=lambda p:(p@n+co[2]/np.sqrt(1+co[0]**2+co[1]**2))
    # in-plane axes
    ex=np.array([1,0,co[0]]); ex/=np.linalg.norm(ex); ey=np.cross(n,ex); ey*=np.sign(ey[1])
    for k in('crest','rim','web'):
        p=c[f'{g}_{k}'][::20]; print(k,[(round(float(q@ex)),round(float(q@ey)),round(float(dep(q)))) for q in p])
    # groove: foot line in photo 14, on lines perpendicular to the web from the fold line
    pt=g+'4'; 
    def ray(uv):
        cc=CC[14]; f=np.exp(cc[6]); Rc=Ro.from_rotvec(cc[:3]); dr=Rc.inv().apply(np.r_[(uv-800)/f,1.]); o=Rc.inv().apply(-cc[3:6]); k=PO.index(pt); Rp=Ro.from_rotvec(P[k,:3]); return Rp.inv().apply(o-P[k,3:])*M,Rp.inv().apply(dr)*M
    fold=T[g+'_fold'][(14,pt)]; root=T[g+'_root'][(14,pt)]
    F3=[]; 
    for uv in fold:
        o,dv=ray(uv); t=-(dep(o))/(dv@n); p=o+t*dv; F3.append(p)
    print('fold in plane',[(round(float(q@ex)),round(float(q@ey))) for q in F3])
    for p in F3:
        pr=np.array([proj(CC[14],pose(P,PO.index(pt),(p+n*h)[None]))[0][0] for h in range(0,120,2)]); from_=np.array([np.min(np.linalg.norm(np.array([np.interp(np.linspace(0,1,400),np.linspace(0,1,len(root)),root[:,j]) for j in(0,1)]).T-q,axis=1)) for q in pr]); i=from_.argmin(); print('groove depth',2*i,'miss px',round(from_[i],1),end='; ')
    print()
