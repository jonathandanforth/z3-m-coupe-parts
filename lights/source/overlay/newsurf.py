import sys; sys.path[:0]=['work/ov','work/w']
from rect import *
E=[(266.7,-676,515),(276.7,-671,529),(287.5,-663.3,543.6),(298.1,-655.5,558),(309.4,-646.5,573),(321.6,-637.5,588),(331.1,-628.8,597.8),(340.5,-621.2,605.8),(700.6,-450.3,520),(704.5,-440.7,530),(706.9,-433.1,540),(708.7,-425.1,550),(710,-418.4,560),(711,-410.2,570),(711.8,-402.5,580),(712.4,-394.4,589),(712.6,-385.8,598.5),(712.5,-380.7,604)]
D=[(*e,3.) for e in E]+[(707.8,-379.8,609.7,1.),(273.9,-675,508.5,1.)]
for x in range(300,690,20): D.append((x,float(S.y(x,509)),509,.8))
for x,y in ((360,-609),(450,-561),(560,-505),(660,-423),(400,-588),(500,-537),(610,-468)): D.append((x,y,610,.6))
D=np.array(D); u=lambda x:(np.asarray(x,float)-490)/230; NB,NC=6,4
A=lambda x,z:np.concatenate([np.stack([u(x)**k for k in range(NB)],-1),np.stack([u(x)**k*(np.asarray(z,float)-510)/50 for k in range(NC)],-1)],-1)
crown=lambda z:-2.*np.clip(1-((np.asarray(z,float)-562)/56)**2,-1.5,1)
w=D[:,3]; c=np.linalg.lstsq(A(D[:,0],D[:,2])*w[:,None],(D[:,1]-crown(D[:,2]))*w,rcond=None)[0]
def Yn(x,z): x,z=np.broadcast_arrays(np.asarray(x,float),np.asarray(z,float)); return A(x,z)@c+crown(z)
if __name__=='__main__':
    r=Yn(D[:,0],D[:,2])-D[:,1]; print(np.c_[D,r].round(1)); np.save('newsurf.npy',c)
    for k,(a,b) in enumerate(((262,500),(480,722))):
        X=np.arange(a,b,.2); Z=np.arange(496,628,.2); board([('z49a+z49b',-1),('z50b+z50a',1)],Yn,X,Z,f'out/e{k}.jpg')
    X=np.arange(262,722,.33); Z=np.arange(496,628,.33); board([('z17a',-1),('z17b',1),('z23',-1),('z63',-1)],Yn,X,Z,'out/e2.jpg')
