import sys;sys.path.insert(0,'work')
import gsolve;from gsolve import *
gsolve.W,gsolve.H=1536,2048
s=1536/1440
N=['clip R3','clip Rin','clip Lin','clip L3','clip R2','res cap','R stud in','R strut top','crank','alternator?']
P3=[(-287,653,823),(-80,632,838),(80,632,838),(287,652,823),(-452,692,812),(347,464,779),(-435.8,85.2,768),(-494,75,775),(-6,-215,344),(230,-170,430)]
P2=[(450,163),(697,162),(893,162),(1130,170),(222,170),(1325,285),(85,572),(48,520),(868,1525),(1310,1320)]
P2=[(a*s,b*s) for a,b in P2]
S=[((60,-900,1500),(0,200,650)),((0,-1100,1400),(0,100,600)),((-100,-800,1700),(0,100,600))]
for use in([0,1,2,3,5,6,7],[0,1,2,3,5,6,7,8]):
    c,v=solve([P3[i] for i in use],[P2[i] for i in use],starts=S,f0=1300);print(c);report(v,N,P3,P2)
np.save('work/camnf.npy',v)
import trimesh
D='project/w/d3/stl/'
for n in('timing-cover-bolts','front-cover-bolts','crank-pulley','water-pump-pulley','alternator-pulley','steering-pump-pulley','belt-idler','ac-compressor-pulley','tensioner-pulley','ac-belt-tensioner-pulley'):
    try:
        for b in trimesh.load(D+n+'.stl').split(only_watertight=False)[:4]:
            if b.volume>300:print(n,b.bounds.mean(0).round(0).tolist(),b.bounds.round(0).tolist())
    except Exception as e:pass
