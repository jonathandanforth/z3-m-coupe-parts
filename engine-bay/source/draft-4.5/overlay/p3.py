from pk import *
for l in(-205,-190,-172,-160,-145,-130,-112,-98,-85,-72,-65,-50,-40,-33):
    ss=np.arange(50,-22,-5.);r=pick([(l,s) for s in ss]);print(l,[(int(s),round(a,1),round(c,1)) for s,(a,b,c) in zip(ss,r)])
