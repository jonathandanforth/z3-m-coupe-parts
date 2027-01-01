exec(open('crest.py').read().split("for k in Q: print")[0])
Q=dict(sj=[(x/2,y/2+80) for x,y in [(620,340),(640,305),(700,265),(780,225),(860,190),(940,165),(1050,150),(1200,148),(1350,152),(1500,162),(1650,178),(1700,195),(1725,225),(1728,300),(1715,370),(1680,405),(1500,408),(1200,400),(900,403),(720,390),(640,360),(620,340)]],
 ff=[(x/2+350,y/2) for x,y in [(1722,310),(1500,285),(1250,275),(1150,240),(1105,205),(1092,180),(1095,150),(1110,125),(1150,103),(1200,93),(1280,87),(1380,85),(1480,87),(1580,90),(1722,97)]],
 qx=[(180,310),(185,295),(215,272),(270,245),(330,225),(400,209),(480,202),(560,200),(650,201),(740,204),(800,210),(828,225),(832,245),(822,300),(805,335),(780,350),(740,355),(600,345),(450,340),(300,342),(215,335),(180,310)])
lid=trimesh.load('n6/airbag_lid.stl')
import itertools
def plane(k,ax,v):
    P=[]
    for px in dens(Q[k]):
        o,d=ray(C[k],px); t=(v-o[ax])/d[ax]
        if t>0: P.append(o+d*t)
    return np.array(P)
rows=[]
for ax,vals in ((0,range(-200,-500,-30)),(1,range(860,1080,20))):
    for v in vals:
        oth=[i for i in range(3) if i!=ax]; m=lid.section(plane_origin=np.eye(3)[ax]*v,plane_normal=np.eye(3)[ax]); 
        ends=[]
        if m is not None:
            s=m.vertices; s=s[s[:,2]>0]; o1=1-ax; ends=[s[s[:,o1].argmin()].round(0).tolist(),s[s[:,o1].argmax()].round(0).tolist()]
        out=[]
        for a,b in itertools.combinations(Q,2):
            A,B=plane(a,ax,v)[:,oth],plane(b,ax,v)[:,oth]; D=np.linalg.norm(A[:,None]-B[None],axis=2)
            L=[]
            for r_ in range(3):
                i,j=np.unravel_index(D.argmin(),D.shape)
                if D[i,j]>4: break
                p=(A[i]+B[j])/2
                if 760<p[1]<885: L.append((p.round(0).tolist(),round(float(D[i,j]),1)))
                D[np.linalg.norm(A-A[i],axis=1)<45]=99
            out.append((a+b,L))
        print('XY'[ax],v,'model ends',ends); [print('     ',*o) for o in out]
