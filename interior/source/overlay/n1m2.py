from n1meas import *
K=lambda x,y:np.array([x/2.6+820,y/2.6+950])
RG=B['shifter_ring'].copy(); RG.apply_transform(np.diag([-1.,1,1,1])); RG.invert()
def rh(uv,d): return hit(uv,(PT_[0]+PT_[1]*d,PT_[1]))
print('screws photo',{k:rh(v,4).round(1).tolist() for k,v in dict(s1=K(633,330),s2=K(1583,312),s3=np.array((931,1886))).items()})
# model ring: screw heads = small holes/caps; section 1 mm under crest
cr=RG.vertices; print('ring crest z over plane',float(((cr-PT_[0])@PT_[1]).max()),'min',float(((cr-PT_[0])@PT_[1]).min()))
# outer and inner edge of the chrome band in the photo at three places
for n,o,i in (('front straight',K(300,650),K(395,735)),('front straight 2',K(560,300),K(700,420)),('corner',K(1040,75),K(1040,205)),('right run',K(1500,215),K(1440,330)),('right run 2',K(1850,440),K(1850,625))):
    a,b=rh(o,0),rh(i,0); print(n,'outer',a.round(1),'inner',b.round(1),'width',np.linalg.norm(a-b).round(1))
sec=RG.section(plane_origin=PT_[0]+PT_[1]*1.,plane_normal=PT_[1]); 
for e in sec.discrete: print('model ring loop',len(e),'x',e[:,0].min().round(1),e[:,0].max().round(1),'y',e[:,1].min().round(1),e[:,1].max().round(1))
# opening's lower flange, inner edge, taken 13 mm under the face
for n,p in dict(frontL=K(480,825),frontR=K(740,560),corner=K(1050,455),right=K(1385,585),right2=K(1550,710),right3=K(1820,860),frontLL=K(110,1430)).items(): print('flange inner',n,rh(p,-13).round(1))
for n,p in dict(w1a=K(585,690),w1b=K(485,825),w2a=K(305,1070),w2b=K(180,1230),r1a=K(1390,550),r1b=K(1550,660),r2a=K(1650,715),r2b=K(1820,850)).items(): print('notch',n,rh(p,-13).round(1))
from trimesh import Trimesh
for d in(-2,-6,-10,-12.5):
    s=S.section(plane_origin=PT_[0]+PT_[1]*d,plane_normal=PT_[1]); o=[]
    for e in s.discrete:
        q=e[(abs(e[:,0])<72)&(e[:,1]>1205)]; 
        if len(q)>3: o.append((q[:,0].min().round(1),q[:,0].max().round(1),q[:,1].min().round(1),q[:,1].max().round(1)))
    print('model at',d,[tuple(map(float,t)) for t in o])
