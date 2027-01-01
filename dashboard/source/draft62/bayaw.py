"""ba.py again, with the center stack's turn (theta, about X 0, Y 1165) as an unknown and the dash ends mirrored. bayaw.py MIRROR(mm or 0) THETA(free or deg)"""
import sys,pickle; mir=float(sys.argv[1]); th=sys.argv[2]; s=open('ba.py').read()
i=s.index("import json as _j"); j=s.index("RI=dict(big"); s=s[:i]+"XT=[]\n"+s[j:]
A="        # symmetry of the dash"; B="        return (np.array(r),D) if parts"
i=s.index(A); j=s.index(B)
new='''        for a,b in(('R1','R4'),('R2','R3')): r+=[(g(a)[2]-g(b)[2])/1.5]
        yw=(g('R1')[1]-g('R4')[1])/(g('R1')[0]-g('R4')[0]); r+=[((g('R2')[1]-g('R3')[1])/(g('R2')[0]-g('R3')[0])-yw)/.015,yw/.05]
        r+=[((g('R1')+g('R4'))[0]-(g('R2')+g('R3'))[0])/2]
        d2,d1=g('R2'),g('R1'); r+=[((d1[1]-d2[1])-yw*(d1[0]-d2[0])-(-(d1[2]-d2[2])*.16))/1.5]
        r+=[(R['LS']-17)/2]
        if MIR:
            for a,b in(('SVb','LVb'),('SVd','LVd'),('D1','LD1'),('D2','LD2'),('D3','LD3'),('RE','LE')): r+=list((g(a)-g(b)*[-1,1,1])/MIR)
'''
s=s[:i]+new+s[j:]
s=s.replace("r+=list(((X-X0)/S[:,None]).ravel()); g=","t=v[TI]; c_,s_=np.cos(t),np.sin(t); Xp=X0.copy(); q=X0[STI]-[0,1165,0]; Xp[STI]=np.c_[q[:,0]*c_+q[:,1]*s_,-q[:,0]*s_+q[:,1]*c_+1165,q[:,2]]; r+=list(((X-Xp)/S[:,None]).ravel()); r+=[(t-TH0)/THS]; g=")
s=s.replace("list(RI.values())]\n    I0=","list(RI.values()),TH0]\n    I0=").replace("v[-len(rk):]","v[-len(rk)-1:-1]").replace("np.full(len(rk),3.)]","np.full(len(rk),3.),.05]").replace("max_nfev=600","max_nfev=70")
s=s.replace("    rk=list(RI)" ,"    rk=list(RI)").replace("    I0={n:i for","    global TI,STI; TI=len(x0)-1; STI=[N.index(a) for a in N if a[0] in 'HG' and a in('HL','HM','HR','GL','GM','GR') or a in('PTL','PTR','PBL','PBR')]\n    _C,_X,_R=pickle.load(open('work/ov/ba_mirror.pkl','rb')); x0[:nc]=np.concatenate([np.r_[_C[k][:7],_C[k][9]] for k in cams]); x0[nc:nc+3*len(N)]=np.array([_X[n] for n in N]).ravel()\n    I0={n:i for",1)
s=s.replace("s=least_squares(","run.s=s=least_squares(",1)
MIR=mir; TH0=np_=0.
import numpy as np
TH0=0. if th=='free' else np.radians(float(th)); THS=.2 if th=='free' else 1e-4
src=s.split("if __name__")[0]
src=src.replace("P0[_n]=(tuple(_v),2.5)","P0[_n]=(tuple(_v),7)")
exec(src); C,X,R=run(verbose=False); v=run.s.x; J=run.s.jac; sd=np.sqrt(np.linalg.pinv(J.T@J)[TI,TI])
rm={k:round(float(np.sqrt(np.mean([np.sum((proj(C[k],X[n])[0]-O[k][n])**2) for n in O[k]]))),1) for k in cams}
f=lambda a,b:round(float(np.degrees(np.arctan2(X[a][1]-X[b][1],X[a][0]-X[b][0]))),1)
print('MIR',mir,'th',th,'cost',round(run.cost,1),'theta',round(np.degrees(v[TI]),2),'+-',round(np.degrees(sd),2),'| rms',rm,'| line angle: cluster',f('R1','R4'),'vent',f('VLm','VRm'),f('CEL','CER'),f('VSL','VSR'))
print({n:X[n].round(0).astype(int).tolist() for n in('SVa','SVb','SVc','SVd','D1','D2','RE','LVa','LVb','LVd','LE','GL0','GL1','LS','R1','R4','VLm','VRm')})
pickle.dump((C,X,R,v[TI]),open(f'work/ov/by_{int(mir)}_{th}.pkl','wb'))
