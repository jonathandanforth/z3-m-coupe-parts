import sys;sys.path.insert(0,'work')
from bund12 import *
p=np.load('work/bund12.npy');f,v1,v2,pl,cr,X=un(p)
def solve_line(A,B,g=(0,-50)):
    A=np.array(A,float);B=np.array(B,float)
    def r(z):
        o=[]
        for v,P in((v1,A),(v2,B)):
            c=pj(v,f,[(u,z[0],z[1]) for u in np.linspace(80,-560,65)]);o.append(np.interp(P[:,0],*(c[np.argsort(c[:,0])].T))-P[:,1])
        return np.concatenate(o)
    s=least_squares(r,g,loss='soft_l1',f_scale=2);return s.x.round(1),r(s.x).round(1)
def solve_pt(a,b,g=(-200,0,-100)):
    r=lambda z:np.r_[pj(v1,f,[z])[0]-a,pj(v2,f,[z])[0]-b];s=least_squares(r,g);return s.x.round(1),r(s.x).round(1)
if __name__=='__main__':
    print('cover joint',solve_line([F(300,205),F(900,200),F(1600,195)],[(912,500),(1000,481),(1100,458),(1200,440),(1345,413),(1400,401)],(0,50)))
    print('head bottom',solve_line([F(300,553),F(900,553),F(1600,553)],[(985,830),(1107,765),(1151,749),(1250,699),(1367,645)]))
    print('step below ports',solve_line([F(300,496),F(900,496),F(1600,496)],[(822,857),(985,790),(1127,733),(1260,680)],(0,-30)))
    print('ledge above ports',solve_line([F(300,350),F(900,348),F(1600,347)],[(820,690),(900,666),(1000,627),(1100,590),(1200,552),(1290,530)],(0,20)))
    print('pan rail',solve_line([F(300,1190),F(900,1193),F(1100,1200)],[(797,1583),(900,1490),(960,1440),(1000,1400),(1075,1330),(1130,1280)],(30,-330)))
    print('upper rib',solve_line([F(420,712),F(800,712),F(1200,714)],[(965,965),(1040,925),(1090,895),(1170,850),(1240,812)],(-20,-140)))
    for n,a,b in(('bolt1',F(150,150),(648,497)),('bolt2',F(673,150),(1125,412)),('bolt3',F(1212,143),(1316,384)),('bolt4',F(1705,140),(1433,364)),('stud front',F(110,375),(708,770)),('stud4',F(1640,385),(1351,540))):print(n,*solve_pt(a,b))
