from sv2 import *
from sv2 import Q as Q0
Q=[q for q in Q0 if q[0][:3]!='cap']
N=[('tl L',(382,3123,576),(442,1082)),('tl R',(-382,3123,576),(1562,1095))]
if __name__=='__main__':
  T={'tip':((631,2262,827),(540.7,306),(1482.7,349.3)),'sky':((430,2175,855),(643.3,269),(1396.7,305)),'pull':((461,2290,818),(676.7,322),(1361.7,350)),'hold':((494,2872,890),(381,534),(1655,580)),'cap o':((352.8,3069.4,689.5),(461,842),(1575,868)),'cap m':((137,3092,616),(844,973),(1200,980))}
  for c,k in ((0,0),(0,1),(1,0),(1,1)):
    v,cost=fit(Q+N,c,k);R=Ro.from_rotvec(v[:3]).as_matrix();print(c,k,round(cost,1),'f',round(v[6]*1000),v[7:].round(3),(-R.T@v[3:6]).round(0));show(v,Q+N);np.save(f'v3_{c}{k}.npy',v)
    for n,(X,l,r) in T.items():
      a=np.array(X,float);e=pr(v,[a,a*[-1,1,1]])-np.array([l,r]);z=(R@a+v[3:6])[2]/(v[6]*1000);e*=z
      print('   ',n,'too wide',round((e[1,0]-e[0,0])/2,1),'shift',round((e[1,0]+e[0,0])/2,1),'too high',round(-e[0,1],1),round(-e[1,1],1))
