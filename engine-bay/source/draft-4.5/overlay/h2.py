from ray import *
wn=np.array((.77,0,.64));wp=np.array((43,0,100.))+wn*4
tb=lambda x,y:np.array((x,y),float)/3.4+(230,520)
print('low bolt B',hitB(tb(770,775),wn,wp).round(1),'up bolt B',hitB(tb(1455,360),np.array((0,0,1.)),(0,0,53)).round(1))
print('ledge t=72');[print(p,hitB(tb(*p),np.array((1.,0,0)),(72,0,0)).round(1)) for p in[(985,475),(1090,475),(1195,475),(1260,490),(1350,535)]]
print('join');[print(p,hitB(tb(*p),wn,wp-wn*4).round(1)) for p in[(935,385),(860,450),(815,540),(815,640),(835,735)]]
print('mouth t=85');[print(p,hitB(tb(*p),np.array((1.,0,0)),(85,0,0)).round(1)) for p in[(935,700),(985,630),(1070,600),(1150,605),(1240,635)]]
print('rim top u=48');[print(p,hitB(tb(*p),np.array((0,0,1.)),(0,0,48)).round(1)) for p in[(700,840),(880,825),(1000,770),(1100,715),(1240,645),(1340,560),(1460,430),(1570,350)]]
