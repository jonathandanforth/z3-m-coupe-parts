# the finished shape, straight from its STL
from var2 import *
name,ld,what,trim=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
T=Tt if trim=='torn' else Tw;B=vox(trimesh.load(X+name+'.stl'));o=(B&T).sum();B&=~T
un,_=glues(B,T,False);cup=(disc(PX,PY,4.9,-16.14,TOP)|disc(PX+4,PY,3,-16.14,TOP)|disc(PX,PY,6.6,-5.2,TOP));po=cup&~T&~B;po[:,:,zc>TOP]=False
tr=prism([[-6.1,-31.1],[-.5,-31.1],[-.5,-24.1],[-6.1,-24.1]],-7.9,TOP)|prism([[-.5,-31.1],[3.2,-31.1],[3.2,-24.1],[-.5,-24.1]],-6,TOP);re=tr&~T&~B
Z=np.zeros_like(un);G={'all':(un,po,re),'pockets':(Z,po,re),'top':(un,Z,Z),'nopost':(un,Z,re)}[what]
e,S_,d,ne,rr,q=solve(B,T,G[0]|G[1]|G[2],(0,13.5) if ld=='f' else (0,-14.5));print(name,ld,what,trim,'overlap',o,'el',ne,'pad',q,'down %.2f'%d,'res %.0e'%rr)
for n,g in zip(('under trim','post cup','rib trough'),G): rep2(n,e,S_,g)

if 'B' in sys.argv[5:]:
    eb,sb=solve.b;print(' brace itself:');rep2('brace body',eb,sb,B)
