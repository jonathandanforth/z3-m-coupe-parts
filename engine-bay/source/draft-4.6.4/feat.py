import sys;sys.path[:0]=['work','project/w/s4']
import numpy as np,gray3 as G,silver3 as Si
from scipy.interpolate import RegularGridInterpolator as RG
Si.v=np.load('work/camsil.npy');o=np.load('project/w/s4/old_R.npz');I=RG((o['ys'],o['xs']),o['T'],bounds_error=False,fill_value=np.nan)
def hit(r):
    C,d=r;t=np.arange(700,1900,.5);P=C+t[:,None]*d;h=I(np.c_[P[:,1],-P[:,0]]);k=np.where((P[:-1,2]>h[:-1])&(P[1:,2]<=h[1:]))[0];return P[k[0]].round(1).tolist() if len(k) else None
for n,g,s in(('small hole A',(222,383),(180,244)),('small hole B',(52,312),(36,70)),('hose hole',(300,275),(300,178)),('knob foot',(318,490),(228,325)),('square dimple',(425,475),(350,340)),('round dimple beside ground stud',(150,95),None),('black slot',(330,305),None),('tab at tower foot',(140,190),None)):
    print(n,'gray',hit(G.ray(G.Z(*g))),'silver',hit(Si.ray(Si.B2(*s))) if s else '')
