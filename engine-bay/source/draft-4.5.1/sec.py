import sys,trimesh,numpy as np,os,glob,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
# sec.py out axis val x0 x1 y0 y1 names...
o,ax,val,a,b,c,d=sys.argv[1:8];ax=int(ax);val,a,b,c,d=map(float,(val,a,b,c,d));N=sys.argv[8:];I=[i for i in range(3) if i!=ax]
if N==['all']:N=[os.path.basename(f)[:-4] for f in glob.glob('project/w/d3/stl/*.stl')]
fig,g=plt.subplots(figsize=(13,13*(d-c)/(b-a)+.6));n=np.eye(3)[ax];C=plt.cm.tab20.colors;k=0
for x in N:
    f=next((p for p in(f'work/n51/{x}.stl',f'project/w/d3/stl/{x}.stl') if os.path.exists(p)),None)
    if not f:continue
    m=trimesh.load(f);B=m.bounds
    if not(B[0][ax]<val<B[1][ax]) or B[1][I[0]]<a or B[0][I[0]]>b or B[1][I[1]]<c or B[0][I[1]]>d:continue
    s=trimesh.intersections.mesh_plane(m,n,n*val)
    if not len(s):continue
    for i,q in enumerate(s):pass
    from matplotlib.collections import LineCollection as L
    g.add_collection(L(s[:,:,I],colors=[C[k%20]],linewidths=1.3));p=s[:,:,I].reshape(-1,2);p=p[(p[:,0]>a)&(p[:,0]<b)&(p[:,1]>c)&(p[:,1]<d)]
    if len(p):g.text(*p[len(p)//2],x,fontsize=8,color=C[k%20])
    k+=1
g.set_xlim(a,b);g.set_ylim(c,d);g.set_aspect('equal');g.grid(alpha=.3);plt.tight_layout();plt.savefig(o,dpi=80)
