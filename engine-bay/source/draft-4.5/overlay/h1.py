import ray;from ray import *
ray.SH=np.array((4.,1.5))
wn=np.array((.77,0,.64));wp=(43,0,100.)
S=lambda l:np.interp(l,[-172,-150,-130,-111,-95,-75,-55,-35,-14.5],[78.5,88,96.3,103.4,105.6,107.2,107.2,105.8,103.6])
print('join on wall');[print(p,hit(p,wn,wp).round(1)) for p in[(318,683),(306,690),(300,697),(296,705),(296,713),(299,721),(301,735),(302,747),(286,731)]]
print('ledge at t=72');[print(p,hit(p,np.array((1.,0,0)),(72,0,0)).round(1)) for p in[(310,721),(319,717),(330,714),(345,715),(366,712),(380,715),(398,719)]]
print('window top on shelf');[print(p,hit(p,np.array((0,.29,1)),(0,0,99.4)).round(1)) for p in[(324,679),(377,677),(308,681),(218,706)]]
for t in(86,90):print('mouth at t',t);[print(p,hit(p,np.array((1.,0,0)),(t,0,0)).round(1)) for p in[(317,752),(322,744),(332,738),(345,735),(358,735),(370,737),(379,739)]]
print('rim inner line, u=47');[print(p,hit(p,np.array((0,0,1.)),(0,0,47)).round(1)) for p in[(300,752),(318,760),(340,755),(360,750),(380,745),(388,739),(395,731),(410,705),(420,690)]]
print('rim outer low edge, u=30');[print(p,hit(p,np.array((0,0,1.)),(0,0,30)).round(1)) for p in[(320,768),(340,766),(370,759),(395,752),(417,728),(435,690)]]
print('fins on t=90');[print(p,hit(p,np.array((1.,0,0)),(90,0,0)).round(1)) for p in[(325,747),(331,755),(340,739),(348,748),(362,737),(367,745)]]
print('left rim/gussets on u=S-20');[print(p,hit(p,np.array((0,-.35 if p[0]<240 else 0,1.)),(0,-130 if p[0]<240 else -90,76 if p[0]<240 else 84)).round(1)) for p in[(217,739),(250,731),(273,722),(215,745),(262,735),(275,728)]]
