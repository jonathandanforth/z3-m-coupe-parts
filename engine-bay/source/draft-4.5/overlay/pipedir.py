import sys;sys.path[:0]=['work']
import numpy as np,trimesh,os
from ef2 import loc
from scipy.spatial import cKDTree as KD
S=[(212,0),(182,0),(160,0),(137,5),(115,20),(93,36),(73,53),(56,63),(39,67),(11,67),(-27,67),(-65,66),(-100,66)]
u=np.array([a for a,b in S],float);o=np.array([b for a,b in S],float);t=np.linspace(-100,185,80);off=np.interp(t,u[::-1],o[::-1])
N='engine-block cylinder-head intake-manifold oil-filter-housing starter-motor starter-solenoid alternator intake-support-front intake-support-rear crank-sensor knock-sensors dipstick-tube manifold-nuts head-gasket oil-filter-cap coolant-sensor cam-adjuster-line idle-valve idle-valve-hose intake-elbow heater-hose-in lower-timing-case servo-hose'.split()
P=[];tag=[]
for n in N:
    f=f'work/n45/{n}.stl';f=f if os.path.exists(f) else f'project/w/d3/stl/{n}.stl'
    if not os.path.exists(f):print('no',n);continue
    m=trimesh.load(f);q=loc(trimesh.sample.sample_surface(m,25000)[0]);k=(q[:,0]<200)&(q[:,0]>-115);P.append(q[k]);tag+=[n]*k.sum()
P=np.vstack(P);T=KD(P);tag=np.array(tag)
for a in range(-120,121,15):
    c=np.c_[t,112+off*np.cos(np.radians(a)),201+off*np.sin(np.radians(a))];d,i=T.query(c);j=d.argmin();print(a,'clear',round(d.min()-12,1),tag[i[j]],c[j].round(0))
