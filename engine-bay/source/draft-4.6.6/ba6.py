import ba5,numpy as np
from ba5 import *
ba5.TGT=loc((323.2,92.3,237.7))[0]
b=np.load('x5b.npy')
def make2(SB,hm=(74.2,1.5),nw=None):
    r0=make(SB,True,hm=hm)
    def res(x,full=False):
        r=r0(x,full)
        if full: return r
        if nw:
            N=U(x,len(x)-22)[4]; v=(car(N*100)-car(np.zeros(3)))[0]/100; r=list(r)+list((v-np.array([-.322,0,.947]))/nw)
        return r
    return res
if __name__=="__main__":
  for SB in(1.,50):
      for nw in(None,.05):
          x=run(make2(SB,nw=nw),b,f'pattern {"45x102" if SB<2 else "free"}, normal {"free" if nw is None else "ear"}')
          np.save(f'x6_{int(SB)}_{0 if nw is None else 1}.npy',x)
