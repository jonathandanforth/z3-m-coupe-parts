from washer65 import *
O='project/w/s6/out/';OL='project/w/s6/outl/';OS='project/w/s6/outstep/';os.makedirs(OS,exist_ok=True)
T=np.array
m=trimesh.load(O+'washer-hose-main.stl').vertices;E=m[m[:,1]>m[:,1].max()-1].mean(0);b_=m[abs(m[:,1]-400)<3].mean(0);de=unit(E-b_)
# places of the fittings, hanging under hood and lining
yR=430.
def under(x,y,g=6.5): return T([x,y,low(x,y)-g])
TEE=under(-322,yR,7.);
EL={s:NZ[s]+T([0,0,-9.5]) for s in NZ}            # elbow on the lower end of the nozzle
DN=T([0,0,1.])
back=lambda s:unit(T([-0.25 if s=='left' else .25,1,.0]))
print('tee',TEE.round(0),'elbows',{s:v.round(0).tolist() for s,v in EL.items()},'main end',E.round(0),de.round(2))
# right: main hose end -> loop at the hinge -> along the rear edge -> tee
p0=[E-de*.0,E+de*8]
way=line([(-691,428),(-676,433),(-655,432),(-620,428),(-560,429),(-480,430),(-400,430),(-345,430)],5.6,30,1)
h_main=np.vstack([p0,way,[TEE+T([-9,0,0])]])
VR=EL['right']+back('right')*29;VL=EL['left']+back('left')*29      # check valves beside the elbows
d_t=unit(T([1,.02,.01]));d_b=unit(T([.45,-1,0]))
# tee -> right valve (short) ; tee -> left valve (across the hood)
short=np.vstack([TEE+d_b*9,TEE+d_b*20+T([2,0,0]),VR+back('right')*19,VR+back('right')*9])
w2=line([(-290,431),(-240,430),(-160,429),(-80,428),(0,428),(80,428),(160,429),(220,428)],5.2,34)
lng=np.vstack([TEE+d_t*9,w2,VL+back('left')*24,VL+back('left')*9])
seg=[h_main,short,lng]+[np.vstack([EL[s]+back(s)*7,EL[s]+back(s)*20]) for s in EL]
def smoothpts(p,step=22.):
    """evenly spaced points, gently rounded"""
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];n=max(3,int(s[-1]/step));q=np.linspace(0,s[-1],n);c=np.c_[[np.interp(q,s,p[:,k]) for k in range(3)]].T
    for _ in range(1): c[1:-1]=.25*c[:-2]+.5*c[1:-1]+.25*c[2:]
    return c
hoses=[];CP=[]
for p in seg:
    h=None
    for st in(22.,26.,19.,30.,16.):
        h=tube(smoothpts(p,st) if len(p)>2 else p)
        if h is not None: break
    hoses.append(h);CP.append(smoothpts(p,st) if len(p)>2 else p)
from cadquery import Shape
S_={};print('hoses',[(round(h.Volume()),h.isValid(),[round(v) for v in (h.BoundingBox().xmin,h.BoundingBox().xmax,h.BoundingBox().zmin,h.BoundingBox().zmax)]) for h in hoses])
S_['washer-hose']=cq.Compound.makeCompound(hoses)
l=[unit(T([-1.,.013,-.017])),d_t,d_b];b=fuse(rbox(11,9,7,2).translate(P3(TEE-T((0,0,3.5)))),*[q for d in l for q in barb(TEE,d,17)]);S_['washer-hose-tee']=big(cut(b,*[bore(TEE,d) for d in l]))
VP=[(0,0),(2.2,0),(3,2),(2.3,5),(2.3,9.2),(6.2,9.2),(7,10),(7,18),(6,19),(6,26),(2.3,28),(2.3,31),(3,34),(2.2,36),(0,36)]
S_['washer-valves']=compound([big(rev2(v-back(s)*18,back(s),VP)) for v,s in((VR,'right'),(VL,'left'))])
el_=elbow(EL['left'],DN,back('left'));el_=el_.val() if hasattr(el_,'val') else el_;S_['washer-hose-elbow-left']=el_;S_['washer-hose-elbow-right']=el_.mirror('YZ')
from cadquery import exporters
for n,w in S_.items():
    w=w.val() if hasattr(w,'val') else w
    for d,t,a in((O,.05,.25),(OL,.02,.12)) if n!='washer-hose' else ((O,.2,.62),(OL,.08,.4)):
        p=d+n+'.stl'
        for f in(1,.83,.7,1.2,.55):
            w.exportStl(p,t*f,a*f);q=trimesh.load(p);q.merge_vertices()
            if q.is_watertight: break
        if n=='washer-hose': q=trimesh.util.concatenate([tmesh(c,step=6. if d==O else 3.5,ns=14 if d==O else 20) for c in CP])
        q.export(p);print(n,len(q.faces),q.is_watertight,q.bounds.round(0).tolist())
    w.exportStep(OS+n+'.step')
