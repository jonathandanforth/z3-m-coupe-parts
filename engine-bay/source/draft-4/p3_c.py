"""Draft 3, front left of the engine: camshaft adjuster with its solenoid, front cable conduits."""
from sc import *
from preg import *
from ef import *
from p3_a import ebox,sec,ep,top
def plan(p,w0,w1,r=0):
    p=[tuple(map(float,(u,v))) for v,u in p];p=rnd(p,r) if r else p;return top(w0).polyline(p).close().extrude(w1-w0)
ST='#c9c4b4'
@part('cam-adjuster','Housing of the camshaft adjuster',A4,'#d3d0c4','cast aluminum','detailed',SN,note='Its lower half is hidden and guessed.')
def _():
    P=[(82,296),(90,284),(104,280),(128,280),(139,283),(141,300),(137,318),(127,341),(120,349),(103,349),(97,343),(86,318)]
    b=plan(P,-118,-20,4)
    sl=cq.Workplane(cq.Plane(origin=tuple(EP(0,0,0)),xDir=tuple(F),normal=tuple(-L))).polyline([(270,-39.5),(300,-43.5),(342,-55),(351,-63),(351,-90),(338,-118),(270,-118)]).close().extrude(-260);b=b.intersect(sl)
    b=fil(b,2,None) if 0 else b
    # tilted shoulders beside the raised middle
    b=cut(b,sec([(76,-30),(97,-30),(97,-41),(82,-52),(76,-52)],270,360) if 0 else plan([(78,300),(95,300),(95,346),(78,346)],-47,0,2))
    cy=cyl(EP(276,113,-57),F,16,21);ea=[]
    ea.append(fuse(ebox(281,292,136,163,-79,-68,3),cyl(EP(287,155,-79),U,12,7)))                              # right ear
    ea.append(fuse(cyl(EP(301,84,-84),U,42,8.2),plan([(84,293),(96,293),(96,309),(84,309)],-84,-44)))      # left bolt boss
    web=fuse(plan([(58,326),(62,334),(88,336),(94,318),(86,300),(78,300)],-62,-49,2),plan([(60,330),(90,334),(90,326),(66,322)],-90,-50));web=cut(web,plan([(68,325),(80,328),(82,312)],-57,-40,1.5));ea.append(web)
    nose=rev(EP(343,111,-72),F,[(0,0),(15,0),(15,8),(13.4,10),(0,10)],L)
    b=fuse(b,cy,nose,*ea);return big(cut(b,cyl(EP(287,155,-90),U,30,3.4),cyl(EP(270,113,-57),F,6,14)))
@part('cam-adjuster-solenoid','Solenoid of the camshaft adjuster',A4,'#d8c6a2','plated steel, rusty','detailed',SN)
def _():
    b=rev(EP(209,113,-56),F,[(0,0),(14,0),(17,3),(17,60),(18.2,60.6),(18.2,64),(17,64.6),(17,67.6),(0,67.6)],U);return cut(b,rev(EP(209,113,-56),F,[(0,-1),(5,-1),(5,1.2),(0,1.2)],U))
@part('cam-adjuster-line','Oil line fitting of the camshaft adjuster',A4,'#d6c8a4','plated steel','detailed',SN,note='The pipe behind it is hidden.')
def _():return fuse(rev(EP(238,88,-41),F,[(0,0),(6,0),(6,17),(7.6,17.6),(7.6,20.5),(6,21),(6,30),(7.4,30.6),(7.4,49),(5.4,53),(0,53)],U),hexb(EP(231,88,-41),F,13,8,ch=False),cyl(EP(276,79.6,-38),U,7,3.2))
@part('cam-adjuster-bolts','Bolts of the camshaft adjuster',A4,'#dcd6c2','plated steel','detailed',SN,note='Two pieces in one file.')
def _():return compound([fuse(hexb(EP(301,84,-41.9),U,10,6,fl=16,flh=2),cyl(EP(301,84,-36.2),U,2,3)),hexb(EP(287,155,-66.9),U,10,5.5,fl=15,flh=1.6)])
@part('cam-adjuster-plug','Plug of the camshaft adjuster solenoid',A4,'#3a3b3f','plastic','detailed',SN)
def _():
    d=unit(F*.9-U*.45);b=plan([(133,318),(150,312),(156,332),(140,340)],-104,-84,2);b=fuse(b,coilhose(ep((330,146,-92),(312,149,-82),(292,148,-73),(272,146,-66)),6.4,4.2,1.3));b=fuse(b,coilhose(ep((274,146,-67),(250,144,-60),(236,143,-57)),7.6,5,1.5),tube(ep((238,143,-57),(222,143,-56),(208,146,-55)),6.2));return big(b)
@part('cam-adjuster-plug-clip','Yellow locking clip of that plug',A4,'#f0c814','plastic','detailed',SN,pr=True)
def _():return cut(plan([(136,337),(148,332),(151,340),(139,345)],-102,-86,1),plan([(140,336),(146,333.5),(147.6,338),(141.6,340.6)],-120,-60))
@part('front-loom','Cable conduit across the front of the engine',A6,'#6d7176','plastic','detailed',SN)
def _():return coilhose(ep((222,82,-14),(216,92,-24),(212,108,-38),(208,126,-50),(203,145,-56),(197,165,-60),(192,190,-61),(187,208,-59),(176,226,-64),(150,238,-74)),7.4,1000,0) if 0 else tube(ep((222,82,-14),(216,92,-24),(212,108,-38),(208,126,-50),(203,145,-56),(197,165,-60),(192,190,-61),(187,208,-59),(176,226,-64),(150,238,-74)),7.4)
@part('front-loom-bellows','Corrugated sleeve on the front conduit',A6,'#7b8186','rubber','detailed',SN)
def _():
    b=coilhose(ep((186,120,-47),(189,130,-49),(190,140,-50)),12.4,3.4,2);return big(fuse(b,tube(ep((190,138,-50),(190,150,-51),(188,164,-52)),11.6),tube(ep((187,164,-52),(182,190,-55),(172,216,-60)),7),tube(ep((178,104,-34),(183,113,-42),(187,122,-47)),7)))
