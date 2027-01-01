import sys; sys.path.insert(0,'work/w')
from lib import M,m3; import trimesh,glob,os,itertools
S='work/m-coupe-master/for-other-threads-2027-01-01/taillight/'
P={os.path.basename(f)[10:-4]:M(trimesh.load(f)) for f in sorted(glob.glob('full/*.stl'))}

bb={k:v.bounding_box() for k,v in P.items()}
bad=[k for k,v in P.items() if v.status()!=m3.Error.NoError]; print('bad',bad,len(P))
for a,b in itertools.combinations(P,2):
    A,B=bb[a],bb[b]
    if any(A[i]>B[i+3] or B[i]>A[i+3] for i in range(3)): continue
    k=P[a]^P[b]
    if k.volume()>.3: print(f'{a} x {b}: {k.volume():.1f}',[round(v,1) for v in k.bounding_box()])
for n in ('tail_panel','quarter_left','rear_bumper','hatch_opening','f_water_channel_rear'):
    q=M(trimesh.load(S+n+'.stl'))
    for a in P:
        k=P[a]^q
        if k.volume()>.3: print(f'CAR {a} x {n}: {k.volume():.1f}',[round(v,1) for v in k.bounding_box()])
