import sys,pickle; mode=sys.argv[1]; s=open('ba.py').read()
i=s.index("import json as _j"); j=s.index("RI=dict(big"); s=s[:i]+"XT=[]\n"+s[j:]
if mode!='free':
    w=dict(mirror=4,roof=1.5)[mode]
    s=s.replace("        # symmetry of the dash","        for a,b in(('SVa','LVa'),('SVb','LVb'),('SVd','LVd'),('D1','LD1'),('D2','LD2'),('D3','LD3'),('RE','LE')): r+=list((g(a)-g(b)*[-1,1,1])/%g)\n        # symmetry of the dash"%w)
s=s.replace('max_nfev=600','max_nfev=45'); s=s.replace("    I0={n:i for","    _C,_X,_R=pickle.load(open('work/ov/ba_final.pkl','rb')); x0=np.r_[np.concatenate([np.r_[_C[k][:7],_C[k][9]] if k in _C else x0[8*i:8*i+8] for i,k in enumerate(cams)]),np.array([_X.get(n,P0[n][0]) for n in N]).ravel(),list(RI.values())]\n    I0={n:i for"); exec(s.split("if __name__")[0]); C,X,R=run(verbose=False); _=1
D={}
for k in cams:
    e={n:np.hypot(*(proj(C[k],X[n])[0]-O[k][n])) for n in O[k]}; D[k]=e
print(mode,'cost',round(run.cost,1)); print({k:(round(float(np.sqrt(np.mean(np.square(list(e.values()))))),1),[(n,round(float(v),1)) for n,v in sorted(e.items(),key=lambda t:-t[1])[:4]]) for k,e in D.items()})
print({n:X[n].round(0).astype(int).tolist() for n in('SVa','SVb','SVc','SVd','D1','D2','D3','RE','LVa','LVb','LVd','LD1','LD2','LD3','LE','GL1','GH','LS','R1','R4')}); print({k:(C[k][6].round(),C[k][3:6].round().tolist()) for k in cams})
pickle.dump((C,X,R),open(f'work/ov/ba_{mode}.pkl','wb'))
