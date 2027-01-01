from red2 import *
import gbun
DL,DR=ms('doors','Door seal (51718397375 left, 51718397376 right, number to confirm), left'),ms('doors','Door seal (51718397375 left, 51718397376 right, number to confirm), right')
VV['sealDL']=('B',dense(DL)); VV['sealDR']=('B',dense(DR))
def qedge(k,s):
    v=dense(ms('body',k),8,400000); o=[]
    for z in range(330,800,6):
        w=v[(abs(v[:,2]-z)<6)&(s*v[:,0]>700)]
        if len(w): o.append(w[w[:,1].argmin()])
    return np.array(o)
QR=qedge('Rear quarter panel, right, with the fuel door recess',-1); QL=qedge('Rear quarter panel, left',1); print('quarter edge',QR[::15].round().tolist()); VV['qR']=('B',QR); VV['qL']=('B',QL)
for s,n in((1,'L'),(-1,'R')): PT['st1'+n]=('B',np.array([s*694,1943,570.])); PT['st2'+n]=('B',np.array([s*694,1943,543.]))
def drop(v,*n): OBS[v]=[t for t in OBS[v] if t[0] not in n]
drop('cc84','st1L','st2L'); drop('cc85','st1R','st2R'); drop('cc79','mirL')
OBS['cc84']+=[('st1L',(934,766),12),('st2L',(923,799),12)]+[('sealDL',((1,.18),p),5,25) for p in((896,640),(885,700),(878,760),(862,820),(845,885))]+[('beltL',((.5,.87),p),8,25) for p in((1010,503),(1090,462),(1200,392))]
OBS['cc85']+=[('st1R',(378,692),12),('st2R',(384.5,723.5),12)]+[('sealDR',((-1,.15),p),5,25) for p in((414,560),(421,620),(427,680),(434,740),(447,800),(465,860))]+[('qR',((-1,0),p),5,25) for p in((228,600),(223,660),(226,740),(243,800))]
OBS['cc93']+=[('sealDL',((-1,.15),p),5,25) for p in((146,440),(158,500),(165,560),(176,620),(188,680),(197,720))]+[('sealDL',((-.75,.66),p),5,25) for p in((217,760),(248,800),(320,860))]+[('barR',((-1,-.2),p),6,12) for p in((1152,65),(1142,110))]+[('mirRb',((0,1),(1210,107)),8,40)]
OBS['cc79']+=ext('mirLb',(136,215),(180,178),None,(185,257),5)
if __name__=='__main__':
    use=sys.argv[1]
    if use=='red': p=Prob(OBS,C0,fs=.3,sg=(15,15,15,.1))
    else: C0.update(J); p=Prob({**OBS,**JO},C0,fixed=tuple(J),fs=.3,sg=(15,15,15,.1))
    p.solve(); pickle.dump(({v:p.cam(p.x,v) for v in OBS},p.off(p.x)),open(f'o/red3_{use}.pkl','wb'))
