import sys; zf=sys.argv[1]; sys.argv=['x']
from gs6 import *
z=np.load(zf); o,P,S,kn=model(z)
ss=np.array([-18,-9,0,5,50,100,150,200,250,300.]); ww=np.array([0,12,24,36,48,60,72,84.]); g=rulergap(z,S,ss,ww); print('gap ruler plane to gill skin; rows along the ruler, columns across (0 = lower edge, 50 = upper edge, >50 the fence beyond)'); print(ww)
for a,b in zip(ss,g): print(int(a),b.round(1))
c=z[SL['c1']]; R=cv2.Rodrigues(c[:3])[0]; print('ruler normal in car axes',(R.T@Rr[:,2]).round(3),'zero',((Tr-c[3:]*100)@R).round(1)); u0=(Tr-c[3:]*100)@R; ux=R.T@Rr[:,0]; print('bar tips along the ruler',[round(float((P[PTS.index(k)]-u0)@ux),1) for k in('bf','br')])
