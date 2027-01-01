import ray;from ray import *
import sys;sys.path.insert(0,'project/w/cad3/sheets')
from cover45 import *
ray.SH=np.array((4.,1.5))
def dr(out,L,box=(170,640,450,800),s=6):
    im=Image.open('work/web/ru.png').convert('RGB').crop(box).resize((int((box[2]-box[0])*s),int((box[3]-box[1])*s)),3);d=ImageDraw.Draw(im)
    for c,p in L:
        q=ray.pj(*np.array(p,float).T);d.line([tuple((a-box[:2])*s) for a in q],fill=c,width=2)
    im.save(out)
if __name__=='__main__':
    top=[(t,l,u) for (t,l),u in zip(PLAN,UT)]
    print('20 mm down along u:',(ray.pj(96,10,47)-ray.pj(96,10,27)).round(1),'10 mm forward',(ray.pj(96,10,47)-ray.pj(86,10,47)).round(1))
    D,T,s=0,0,0;L=[('red',top),('orange',[(t,l,u-20) for t,l,u in top]),('cyan',[(71.5,l,u) for l,u in LED]),('lime',[(85,l,u) for l,u in MOUTH]),('yellow',[(44,l,u) for l,u in S44]),('magenta',[(38.2,l,np.interp(l,*SLP.T)) for l in range(-200,-14,6)])]
    dr('work/web/l2.png',L)
