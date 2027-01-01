from covfit import *
SHR=np.array((4.,1.5))
def rayR(px):
    f,rx,ry,rz,tx,ty,tz,k1,cx,cy=CR;R_=Ro.from_rotvec((rx,ry,rz)).as_matrix();d=R_.T@np.r_[(np.array(px,float)-SHR-(cx,cy))/f,1.];o=np.array((tx,ty,tz));a=fwd(o)[0];b=fwd(o+d*1000)[0];return a,(b-a)/1000
def hitR(px,n,p):
    o,d=rayR(px);n=np.array(n,float);return o+d*(((np.array(p)-o)@n)/(d@n))
if __name__=='__main__':
    print('--- S')
    N=R@W.U2;up=N
    def on(px,v,w,dz=4.5):
        p=tf(P2(0,v,w))+(0,0,dz);return hitR(px,N,p)
    print('scallop rear corners');pr0=None
    for q in((505,291),(506,345),(508,403),(510,468),(512,538)):print(q,on(q,140,5).round(1))
    print('scallop front/lower corners')
    for q in((517,321),(520,374),(520,436),(522,505),(527,577)):print(q,on(q,155,-13).round(1))
    print('left caps',[on(q,86,20).round(1).tolist() for q in((447.6,501.6),(452.6,261.6))],'stripe ends',on((415,585),53,14).round(1),on((477,584),118,15).round(1))
    print('front low edge of left cover (lip)',on((391,592),36,6).round(1),on((501,592),142,5).round(1),on((525,603),157,-15).round(1))
    print('right caps',[on(q,-93,-26).round(1).tolist() for q in((272.4,529),(304,293))])
    print('filler cap photo', hitR((350,485),(0,0,1),(0,0,769.5)).round(1),hitR((350,485),(0,0,1),(0,0,785)).round(1))
