import sys,trimesh,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, json,os
m=trimesh.load('private/60297670-Scaniverse_2026-12-29_190751.glb',force='mesh')
M=np.array(json.load(open('interior/source/overlay/scan-2026-12-29-1907.json'))['matrix'],float)
a_=np.radians(float(sys.argv[1])); c_,s_=np.cos(a_),np.sin(a_); T=np.eye(4); T[:2,:2]=[[c_,-s_],[s_,c_]]; T[:2,3]=np.array([755,846])-T[:2,:2]@[755,846]
m.apply_transform(T@M)
I='interior/stl/'
mm=[(trimesh.load('work/w/out/door_shell.stl'),'#c90'),(trimesh.load('work/w/out/stl/door_hinge_door_half.stl'),'b'),(trimesh.load('work/w/out/stl/door_hinge_nuts.stl'),'b')]+[(trimesh.load(I+n+'.stl'),'g') for n in('door_panel_main','door_panel_upper','door_insert_front') if os.path.exists(I+n+'.stl')]
T=[0,17.,4.]
q_=trimesh.load('work/w/out/door_shell.stl').apply_translation(T); mm.append((q_,'m')); q2=trimesh.load(I+'door_panel_main.stl').apply_translation([0,20.,4.]); mm.append((q2,'c'))
f,ax=plt.subplots(1,4,figsize=(26,11))
for x,z in zip(ax,(430,540,600,700)):
    for q,c in mm+[(m,'r')]:
        L=trimesh.intersections.mesh_plane(q,[0,0,1],[0,0,z])
        for s in L: x.plot(s[:,1],s[:,0],c=c,lw=1.6 if c=='r' else .9)
    x.set_xlim(850,990); x.set_ylim(640,800); x.set_aspect('equal'); x.grid(); x.set_title(f'Z {z} red=scan')
# direction of the card face
plt.tight_layout(); plt.savefig('work/w/edge/sl3.png',dpi=70)
