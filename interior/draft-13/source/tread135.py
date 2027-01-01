"""Door sill cover of draft 13.5: the shape of 13.4, drawn with 30 smooth faces instead of 3,000 flat facets."""
import sys; sys.path.insert(0,'work/w/build'); sys.argv=['sill134.py','none']
import numpy as np,math
t=open('work/w/build/sill134.py').read(); t=t[:t.index("if which=='tread':")]; exec(compile(t,'sill134','exec'))
a_=src; src=src.replace("W=np.array([rx,y,Z0+rh])","w_=(lambda t:t*t*(3-2*t))(min(1,max(0,(y-1690)/67.))); W=np.array([rx,y+7*w_,Z0+rh])").replace("(b*np.array([-1,0,0]) if s[0]=='y' else 0)","(b*(1-w_)*np.array([-1,0,0]) if s[0]=='y' else 0)")      # the inner flank runs into the rear sweep without a jump
assert src.count('w_=(lambda')==1 and src.count('b*(1-w_)')==1
ns={}; exec(compile(src,'sill','exec'),ns); import strips
ST2=[('y',y) for y in sorted({1016,1017.2,1018.5,1020.3,1022.5,1026,1030,1035,1040,*range(1050,1750,20),1757})]+[('a',a) for a in range(4,90,4)]+[('a',90)]
g=np.array([ns['prof'](s) for s in ST2]); g[:,:,1]=ns['M_'](g[:,:,1]); S2=np.array([ns['arc'](s) for s in ST2])
def smooth():
    du=np.gradient(g,S2,axis=0); dv=np.gradient(g,axis=1); N=np.cross(du,dv); N/=np.linalg.norm(N,axis=2)[:,:,None]+1e-9
    if N[6,7,2]<0: N*=-1
    TW=np.array([1.5,1.5,1.7,2.1]+[ns['TH']]*(g.shape[1]-4)); return strips.thin(g,g-N*TW[None,:,None],[(0,6),(6,7),(7,8),(8,9),(9,10),(10,12),(12,17)])
if __name__=='__main__':
    old=ns['build'](); s=smooth(); print('flat facets',round(old.volume)); ns['build']=lambda:s
    D='work/w/c13/new/'; ns['parts'](lambda n,t_,a,q,*r,**k:out(n,q),'x')
