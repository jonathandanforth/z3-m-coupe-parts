from joint import *
# dash split: K cluster, D vents+light switch (driver), M middle/passenger dash
for n in ('cF','cS','cT','cW'): PT[n]=('K',PT[n][1])
for n in ('cv','sventR','glock'): PT[n]=('M',PT[n][1])
VV['abag']=('M',VV['abag'][1])
o={**OB2,**OBS,**JO}; CA.update(J); W=pickle.load(open('o/j_batredjon.pkl','rb'))[0]
CA.update({v:W[v] for v in W if v not in J})
p=Prob(o,CA,fixed=tuple(J),groups='CDKMWP',tip='',fs=.3,sg=(1.0,15,15,.05)); p.solve(); pickle.dump(({v:p.cam(p.x,v) for v in o},p.off(p.x)),open('o/j2.pkl','wb'))
