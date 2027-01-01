from rect import *
sm=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1))
def dyH(x,z): return 36*sm((np.asarray(x,float)-585)/135)*sm((np.asarray(z,float)-562)/54)-3.5*sm((np.asarray(x,float)-600)/80)*np.exp(-((np.asarray(z,float)-546)/14)**2)
Y=lambda x,z:S.y(x,z)+dyH(x,z)
if __name__=='__main__':
    for n in('SE','CO','KO','S','T1','T3','FT','FB','RT','RB'): print(n,pts[n].round(1),sd[n].round(1))
    for k,(a,b) in enumerate(((262,500),(480,722))):
        X=np.arange(a,b,.2); Z=np.arange(496,628,.2); board([('z49a+z49b',-1),('z50b+z50a',1)],Y,X,Z,f'out/e{k}.jpg')
