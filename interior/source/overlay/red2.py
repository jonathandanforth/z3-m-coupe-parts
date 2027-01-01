from red import *; import sys
Z=pickle.load(open('o/red0.pkl','rb')); 
for v in C0: q=Z[v]; C0[v]=Cam(q[0],q[1],q[2],1280,960)
OBS['cc84']=[t if t[0] not in('st1L','st2L') else (t[0],t[1],25) for t in OBS['cc84']]; OBS['cc85']=[t if t[0] not in('st1R','st2R') else (t[0],t[1],40) for t in OBS['cc85']]
J={v:camload(f'o/{v}_ba.npz') for v in('7812','7813','7814','7815','7818','7819')}
JO={'7812':[('BL',(1001,355.7),3),('BM',(1035.7,354),3),('BR',(1069,355),3),('TL',(1005.4,321),3),('TM',(1041,320),3),('TR',(1071.4,322),3),('seamL',(1036,456),3)],
'7813':[('BL',(1012,395),3),('BM',(1057,394),3),('BR',(1101,395),3),('TL',(1015,348),3),('TM',(1060.5,348),3),('TR',(1107,350),3),('seamL',(1067.5,529),3)],
'7814':[('BL',(1.5,48),4),('BM',(83,44),4),('BR',(164,50),4),('seamL',(130.5,407),4),('ring',(R,(183,195)),4),('ring',(B,(85,293)),4)],
'7818':[('seamL',(487,265),4)]+ext('ring',(341,92),(528,62),(561.5,85),(410,177),4)}
if __name__=='__main__':
    use=sys.argv[1] if len(sys.argv)>1 else 'red'
    if use=='red': p=Prob(OBS,C0,fs=.3,sg=(15,15,15,.1)); p.solve(); pickle.dump(({v:p.cam(p.x,v) for v in OBS},p.off(p.x)),open('o/red1.pkl','wb'))
    if use=='owner': p=Prob(JO,J,fixed=tuple(J),groups='C',sg=(15,15,15,.1)); p.solve(); print(p.terms(p.x))
    if use=='both': 
        C0.update(J); p=Prob({**OBS,**JO},C0,fixed=tuple(J),fs=.3,sg=(15,15,15,.1)); p.solve(); pickle.dump(({v:p.cam(p.x,v) for v in OBS},p.off(p.x)),open('o/red1.pkl','wb'))
