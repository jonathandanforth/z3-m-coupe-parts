exec(open('work/w/ba.py').read().split("tip=E3")[0]); 
from scipy.optimize import least_squares
def proj(p,P):
    Q=R.from_rotvec(p[1:4]).apply(np.atleast_2d(P))+p[4:7]; return np.c_[p[0]*1000*Q[:,0]/Q[:,2]+C[0],p[0]*1000*Q[:,1]/Q[:,2]+C[1]]
d=np.load('work/w/ba2.npz'); cam=dict(zip(d['V'],d['cam']))
P={'low inner bottom':dict(z22=(923,561),z27=(847,542)),'low outer bottom':dict(z22=(1102,608),z27=(1057,583),z18=(1036,619)),'high inner bottom':dict(z22=(515,565),z27=(469,550)),'high outer bottom':dict(z22=(697,613),z27=(632,592),z18=(651,669)),
'low crescent':dict(z22=(1261,473),z27=(1161,446),z18=(1140,531)),'high crescent':dict(z22=(788,507),z27=(694,483),z18=(705,608)),'turn inner bottom':dict(z22=(1198,602),z27=(1123,567)),'turn outer top':dict(z22=(1536,344),z27=(1448,317),z18=(1425,350)),'turn outer bottom':dict(z22=(1390,611),z27=(1340,575),z18=(1270,585)),
'roof back inner':dict(z22=(550,325),z27=(490,300),z18=(450,495)),'roof back mid':dict(z22=(1007,330),z27=(923,305),z18=(909,452)),'roof back outer':dict(z22=(1552,262),z27=(1470,232),z18=(1440,250)),
'floor back a':dict(z33=(1257,698),z23=(1337,304)),'floor back b':dict(z33=(1164,655),z23=(1172,326)),'floor back c':dict(z33=(975,701),z23=(937,504)),'floor back d':dict(z33=(807,601),z23=(676,474)),'floor back e':dict(z33=(605,651),z23=(502,642)),'floor back f':dict(z33=(407,544),z23=(259,617)),
'inner bracket top':dict(z22=(655,177),z27=(575,180)),'outer bracket top':dict(z22=(1205,164),z27=(1097,148)),'inner bracket foot L':dict(z22=(545,320),z27=(485,300),z18=(445,475)),'outer bracket foot L':dict(z22=(1090,325),z27=(973,295),z18=(955,430)),
'vent high':dict(z21=(1200,890)),'rear flange low-back B':dict(z33=(1215,600),z23=(1190,235)),'rear flange top inner':dict(z21=(1220,748),z31=(1255,697)),'rear flange top outer':dict(z21=(640,795),z31=(560,735)),'lower adj housing':dict(z33=(868,455),z23=(745,310)),
'high boot top':dict(z21=(1080,840),z31=(1120,775)),'high boot L':dict(z21=(998,868),z31=(995,815)),'high boot R':dict(z21=(1170,920),z31=(1200,850)),'low boot R':dict(z21=(833,930),z31=(825,900)),'turn sock top':dict(z21=(415,850),z31=(365,805)),'turn neck base':dict(z21=(400,800),z31=(350,740)),'top outer end':dict(z21=(240,890),z31=(172,848)),'side clip in':dict(z21=(1310,730),z31=(1330,650))}
Y0=np.array([500,-450,570.])
for n,o in P.items():
    def e(x): return np.r_[np.concatenate([(proj(cam[k[1:]],x)[0]-v)/4 for k,v in o.items()]),(x-Y0)/150]
    r=least_squares(e,Y0); f=float(HL.y(r.x[0],r.x[2])); print(f"{n:22s}",r.x.round(0),'behind face',round(r.x[1]-f),'err',[round(float(np.linalg.norm(proj(cam[k[1:]],r.x)[0]-v))) for k,v in o.items()])
