import numpy as np
from scipy.optimize import least_squares
def fit(t,x):
    t=np.array(t,float);x=np.array(x,float)
    f=lambda p,t:(p[0]*t+p[1])/(p[2]*t+1);s=least_squares(lambda p:f(p,t)-x,(-4.3 if x[-1]>x[0] else 4.3,x.mean(),0),x_scale=(1,1000,1e-4));p=s.x;inv=lambda x:(x-p[1])/(p[0]-p[2]*np.array(x,float));return inv,s.fun
B=[143.4-91*i for i in range(6)]
inv,r=fit(B,[511.5,903.5,1295,1677,2062.5,2445]);print('top cam resid px',r.round(1))
for n,x in(('front journal',(183,257)),('ring',(255,325)),('flange',(92,183)),('lobe1a',(405,495)),('lobe1b',(575,660)),('lobe3a',(1178,1245)),('lobe3b',(1345,1408)),('lobe4a',(1562,1622)),('lobe4b',(1725,1790)),('lobe6b',(2495,2570)),('hex',(1465,1530)),('rear block',(2605,2668))):print(n,inv(np.array(x)).round(1))
inv,r=fit(B,[2431,2020,1607,1213,815,422]);print('low cam resid px',r.round(1))
for n,x in(('front journal',(2705,2795)),('ring',(2640,2700)),('black wheel back',(2715,2800)),('steel disc',(2880,2925)),('second disc',(2925,2985)),('studs',(2960,2990)),('lobe1f',(2480,2570)),('lobe1r',(2320,2385)),('lobe3',(1665,1725)),('lobe4',(1090,1160)),('lobe4f',(1262,1330)),('hex',(1385,1430)),('rear block',(205,290))):print(n,inv(np.array(x)).round(1))
# carriers: centers of the lifter bores, d unknown
for nm,x,sg in(('low carrier',[354,506,731,886,1109,1265,None,1642,1865,2020,2250,2405],1),('top carrier',[269,418,628,780,992,1141,1353,1500,1706,1854,2070,2218],-1)):
    i=[k for k in range(12) if x[k] is not None];X=np.array([x[k] for k in i],float)
    T=lambda d:np.array([(B[k//2]+(d if k%2==0 else -d))*1. if sg>0 else B[5-k//2]+(-d if k%2==0 else d) for k in i])
    f=lambda p,t:(p[0]*t+p[1])/(p[2]*t+1);s=least_squares(lambda p:f(p,T(p[3]))-X,(-4.2*sg,X.mean(),0,18),x_scale=(1,1000,1e-4,1));p=s.x;print(nm,'half spacing',p[3].round(2),s.fun.round(1));inv=lambda x:(np.array(x,float)-p[1])/(p[0]-p[2]*np.array(x,float));print('ends',inv([125,2480] if sg>0 else [195,2440]).round(1))
