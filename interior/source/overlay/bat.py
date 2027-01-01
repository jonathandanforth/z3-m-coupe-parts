from red3 import *
PT.update(sventR=('D',BC('dash:side_vent_right')),glock=('D',BC('dash:glove_box_lock') if 'dash:glove_box_lock' in D else BC('glove_box_lock')),obd=('C',np.array([-156,1080,528.])),scrR=('C',np.array([-190,925,590.])),bezR=('B',np.array([-657,1398,652.])),btnR=('B',np.array([-655,1772,818.])),ign=('W',BC('ignition_lock_cylinder')),mplate=('W',BC('steering_wheel_m_plate')),buckR=('S',BC('belt_buckle_button_R')))
VV['treadR']=('B',dense(D['door_sill_tread_R'],10)); VV['treadL']=('B',dense(D['door_sill_tread'],10)); VV['barR']=('B',dense(MESH['barR'][1]))
VV['clut']=('P',dense(D['clutch_pedal_pad'],5)); VV['brk']=('P',dense(D['brake_pedal_pad'],5))
OB2={
'b11':[('badge',(374.7,374.7)),('light',(114.7,438),6),('sventL',(77,470),12),('haz',(557,440)),('bezR',(575,227),5),('btnR',(758,170),6),('barR',((-1,0),(490,145)),6,8),('st1L',(960,810),10),('st2L',(928.7,832),10)]+ext('rim',(244,330),(300,214.7),(447,400),(390,537))+ext('ring',(414,450),None,(525,440),(470,463))+[('sealL',(n,p),6,25) for n,p in(((.35,.93),(293,187)),((.3,.95),(400,143)),((.12,.99),(553,117)),((.05,1),(733,104.7)),((0,1),(980,102)))]+[('gas',((0,1),(80,700)),8)],
'b17':[('TR',(475,40)),('BL',(383,56.7)),('BM',(417,80)),('BR',(454,104.7)),('haz',(212,260)),('wsL',(216.7,181)),('wsR',(293,238.7)),('sventR',(1020,86.7),8),('glock',(800,136.7),8),('obd',(550,153),6),('scrR',(621,83),8)]+ext('ring',(217,200),(290,131),(394.7,170),(270,231)),
'b01':[('TL',(623,240)),('TM',(693.6,265)),('TR',(780.6,296.7)),('BL',(590.6,347)),('BM',(657,381)),('BR',(734.7,421)),('haz',(230,801)),('obd',(930,498.7),6),('wsL',(285,595)),('wsR',(413,732)),('scrR',(1081,351),10),('ign',(450.7,120),8)]+ext('ring',(274,655),(510,477),(613,590),(370,718.7))+[('rim',((0,1),(163,274.7)),5),('rim',((-1,0),(102,120)),8,30)],
'b14':[('badge',(629,500)),('mplate',(608,770.7)),('light',(362.7,384.7),6),('BR',(1064,620)),('TR',(1070,546.7)),('BM',(993,621)),('cv',(1060,378),8)]+ext('rim',(235,500),(620,88.7),(1016,500),(620,868.7))}
CB={'b11':look((1350,1150,1350),(200,1500,650),900,1210,908),'b17':look((-1100,1950,1350),(-350,1250,450),900,1210,908),'b01':look((-500,1850,1000),(-20,1230,560),900,1210,908),'b14':look((310,1800,900),(310,1200,780),900,1210,908)}
if __name__=='__main__':
    for v in OB2:
        best=None
        for f0 in (850,1100):
            c=CB[v]; c=Cam(c.rv,c.C,f0,1210,908); p=Prob({v:OB2[v]},{v:c},groups='CDWPS',sg=(2,2,2,.03),fs=.25); p.solve(verbose=0); t=p.terms(p.x); e=float(np.sum([min(9,(a[3]/a[4])**2) for a in t]))
            if best is None or e<best[0]: best=(e,p)
        CB[v]=best[1].cam(best[1].x,v); c=CB[v]; print(v,round(best[0],1),c.C.round(),round(c.f),' '.join(f'{a[1]}{a[2]}{a[3]:.0f}' for a in best[1].terms(best[1].x)))
    pickle.dump({v:(c.rv,c.C,c.f) for v,c in CB.items()},open('o/bat0.pkl','wb'))
