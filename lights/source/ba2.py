# free lens edge curves: bottom B(t), crease T(t), floor back edge; cameras and points free, weak prior to the body model
src=open('work/w/ba.py').read().split("def err(q,stage)")[0]; exec(src)
q=np.load('ba_seed.npy'); cam0=q[:7*nv].reshape(nv,7); XX=q[7*nv:].reshape(-1,3)
from scipy.interpolate import CubicSpline
# curves run from tip to outer top corner
def side(lower):
    k0=np.argmin(E[:,0]+E[:,1]*.6); k1=np.argmax(E[:,0]*.6+E[:,1]); n=len(E)
    a=np.arange(k0,k0+((k1-k0)%n)+1)%n; b=np.arange(k0,k0-((k0-k1)%n)-1,-1)%n; A,Bb=E[a],E[b]; lo,up=(A,Bb) if A[:,1].mean()<Bb[:,1].mean() else (Bb,A); c=lo if lower else up
    return res(np.c_[c[:,0],HL.y(c[:,0],c[:,1]),c[:,1]],9)
CB0,CT0=side(1),side(0); print('model bottom edge',CB0.round().tolist()); print('model top edge',CT0.round().tolist()); 
def crv(C,n): return CubicSpline(np.linspace(0,1,len(C)),C)(np.linspace(0,1,n))
eb={v:np.array(edge[v]) for v in edge}
bot={'22':eb['22'][:11],'27':eb['27'][:10],'18':eb['18'][:11],'33':np.array(low['33'],float),'23':np.array(low['23'],float)}
top={'22':eb['22'][10:],'27':eb['27'][9:],'18':eb['18'][10:]}
KB={v:(cKDTree(res(bot[v],400)),res(bot[v],30)) for v in bot}; KT={v:(cKDTree(res(top[v],400)),res(top[v],30)) for v in top}
sil={'21':[(1368,621),(1300,582),(1100,577),(914,577),(700,596),(557,639),(436,682),(346,729)],'31':[(1394,569),(1335,524),(1261,501),(1076,502),(891,510),(743,524),(594,558),(446,610),(298,673)]}
KSi={v:res(np.array(sil[v],float),24) for v in sil}
nP=len(names)
def unpack(q): return q[:7*nv].reshape(nv,7),q[7*nv:7*nv+3*nP].reshape(-1,3),q[7*nv+3*nP:7*nv+3*nP+27].reshape(9,3),np.vstack([q[7*nv+3*nP:7*nv+3*nP+3],q[7*nv+3*nP+27:].reshape(7,3),q[7*nv+3*nP+24:7*nv+3*nP+27]])
SP=float(sys.argv[1]) if len(sys.argv)>1 else 25.
def err(q):
    cam,Xp,B,Tt=unpack(q); X=dict(zip(names,Xp)); b=crv(B,60); t=crv(Tt,60); e=[]
    for i,v in enumerate(V):
        p=cam[i]; e.append([(p[0]-1.2)*150])
        for n,o in pts.items():
            if 'z'+v in o: e.append((proj(p,B[0] if n=='TIP' else X[n])[0]-o['z'+v])/5)
        if v in bot:
            a=proj(p,b); e+=[KB[v][0].query(a if v in edge else a[:50])[0]/5,cKDTree(proj(p,crv(B,150))).query(KB[v][1])[0]/4]
        if v in top: a=proj(p,t); e+=[KT[v][0].query(a)[0]/6,cKDTree(proj(p,crv(Tt,150))).query(KT[v][1])[0]/6]
        if v in sil: e.append(cKDTree(proj(p,np.vstack([crv(B,150),crv(Tt,150)]))).query(KSi[v])[0]/8)
    e.append(((Xp-np.array([g[n] for n in names]))/80.).ravel()); e.append(((B-CB0)/[SP*.6,SP,SP*.6]).ravel()); e.append(((Tt[1:-1]-CT0[1:-1])/[SP*.6,SP,SP*.6]).ravel())
    for C_ in (B,Tt): e.append((np.diff(C_,3,axis=0)/12).ravel())
    return np.concatenate(e)
q0=np.r_[cam0.ravel(),XX.ravel(),CB0.ravel(),CT0[1:-1].ravel()]; xs=np.r_[np.tile([.2,.1,.1,.1,50,50,100],nv),np.full(3*nP+48,20.)]
r=least_squares(err,q0,loss='soft_l1',x_scale=xs,max_nfev=80); q=r.x; cam,Xp,B,Tt=unpack(q); X=dict(zip(names,Xp)); X['TIP']=B[0]; print('cost',r.cost)
for i,v in enumerate(V):
    p=cam[i]; s=f"{v} f{p[0]:.2f} "
    if v in bot: s+=f"bottom rms {np.sqrt((cKDTree(proj(p,crv(B,150))).query(KB[v][1])[0]**2).mean()):.1f} "
    if v in top: s+=f"top rms {np.sqrt((cKDTree(proj(p,crv(Tt,150))).query(KT[v][1])[0]**2).mean()):.1f} "
    print(s,*[f"{n}:{np.linalg.norm(proj(p,X[n])[0]-o['z'+v]):.0f}" for n,o in pts.items() if 'z'+v in o])
print('bottom',B.round().tolist()); print('top',Tt.round().tolist())
for n in names: print(n,X[n].round(1),end='; ')
np.savez('work/w/ba2.npz',cam=cam,V=V,names=list(X),X=np.array(list(X.values())),B=B,T=Tt)
