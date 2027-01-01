# four photos again, with the steel's face held at chosen depths; what does each choice cost?
import sys; mode=sys.argv[1]; a=[float(v) for v in sys.argv[2:4]]; sys.argv=['x']
s=open('work/w/ba4.py').read(); s=s[:s.index("if len(sys.argv)<2: np.savez")]
f=lambda z:a[0]-a[1]*(z-400)
add="\nfor n,z in(('em_rt',416),('lat_u',578),('lat_l',545)): i=N.index(n); X0[i,0]=%s; SG[i,0]=2.\n"
if mode=='hold': s=s.replace("O={c:(np.array",  "\n".join(f"i=N.index('{n}'); X0[i,0]={f(z)}; SG[i,0]=2." for n,z in(('em_rt',416),('lat_u',578),('lat_l',545)))+"\nO={c:(np.array",1)
s=s.replace("O={c:(np.array","for q in('bez_f','bez_r','bez_t','bez_b'): D[q]=(D[q][0],None)+tuple(D[q][2:])\nO={c:(np.array",1)   # handle hangs loose in the black door
s=s.replace('max_nfev=300','max_nfev=60').replace("np.r_[z['a'],z['b'],c0,d0,X0.ravel()]","np.r_[Z4['a'],Z4['b'],Z4['c'],Z4['d'],X0.ravel()]"); Z4=__import__('numpy').load('work/w/cams4.npz')
exec(s)
