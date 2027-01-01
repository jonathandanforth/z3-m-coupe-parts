from b4 import *
import trimesh
q=np.load('b4.npy'); c,X,s,k=split(q)
def ray(v,p):
    cc=c[V.index(v)]; u=cv(v,p)[0]; r=(u-[800,602])/cc[6]
    for _ in range(5): r=(u-[800,602])/cc[6]/(1+cc[7]*(r@r))
    d=Ro.from_rotvec(cc[:3]).as_matrix().T@np.r_[r,1]; return cc[3:6],d
def onz(v,p,z): o_,d=ray(v,p); return (o_+d*(z-o_[2])/d[2]).round(1)
def ony(v,p,y): o_,d=ray(v,p); return (o_+d*(y-o_[1])/d[1]).round(1)
if __name__=='__main__':
    print('ridge front',[onz(*a,627).tolist() for a in (('19',(630,418)),('19',(1240,360)),('18',(690,360)),('18',(1300,285)),('22',(820,183)),('22',(1390,185)))])
    print('ridge back',[onz(*a,629).tolist() for a in (('19',(630,390)),('19',(1240,325)),('18',(690,328)),('18',(1300,250)),('22',(820,163)),('22',(1390,163)))])
    print('ribs19',[onz('19',a,628).tolist() for a in ((950,445),(790,540),(925,380),(980,455),(940,530),(1150,505),(740,580))])
    print('window A',[onz('19',a,633).tolist() for a in ((510,480),(545,475),(585,465),(550,545),(470,550))],'B',[onz('19',a,633).tolist() for a in ((1310,390),(1370,385),(1310,440),(1360,465),(1200,490))])
    print('plateA y-497',[ony('22',a,-497).tolist() for a in ((688,85),(745,62),(818,95),(808,165),(736,80),(780,145),(640,165))],[ony('13',a,-497).tolist() for a in ((672,60),(720,40),(796,75),(790,140))])
    print('plateB y-392',[ony('22',a,-392).tolist() for a in ((1435,65),(1488,45),(1568,65),(1565,160),(1473,65),(1535,125))],[ony('13',a,-392).tolist() for a in ((1355,55),(1395,45),(1468,75),(1455,150))])
    h=trimesh.load('m-coupe-master/for-other-threads-2026-12-30/hood.stl'); print(h.bounds.round())
    for x in (330,360,400,442,500,560,600,640,680,705):
        a=[]; f=float(F(x,614.))
        for d in (3,8,15,25,35,50,80):
            for sx in (1,): 
                L,_,_=h.ray.intersects_location([[sx*x,f+d,560]],[[0,0,1]]); a.append(round(float(L[:,2].min())) if len(L) else None)
        print(x,'hood underside at d 3,8,15,25,35,50,80',a)
