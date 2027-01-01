from ov import *
man=json.load(open('fin/parts.json')); import sys
s=float(sys.argv[1]) if len(sys.argv)>1 else 1.; dz=float(sys.argv[2]) if len(sys.argv)>2 else 0; dy=float(sys.argv[3]) if len(sys.argv)>3 else 0
R=[]
for v,k in(('7812','5444a281'),('7813','c352232a')):
    I=im[k].copy(); 
    B=pj(v,np.array([[600,1100,640],[-600,1100,640],[0,700,960]])); a=int(min(B[:,0]))-30,int(max(B[:,0]))+30,int(min(B[:,1]))-20,int(max(B[:,1]))+30; K=3
    c=cv2.resize(I[a[2]:a[3],a[0]:a[1]],None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); c=cv2.convertScaleAbs(c,alpha=1.7,beta=15); o=c.copy()
    for n,col in(('driver_cover',(0,255,0)),('passenger_cover',(0,200,255)),('center_vent',(255,120,0)),('dash_body',(255,0,255)),('side_vent_right',(0,0,255))):
        m=trimesh.load(f'fin/{n}.0.stl'); m.merge_vertices(digits_vertex=4); e=m.face_adjacency_edges[m.face_adjacency_angles>.5]; P=(m.vertices-[0,1100,779])*s+[0,1100+dy,779+dz]; q=((pj(v,P)-[a[0],a[2]])*K*16).astype(int)
        for x,y in e: cv2.line(o,tuple(map(int,q[x])),tuple(map(int,q[y])),col,1,cv2.LINE_AA,4)
    R.append(np.vstack([c,o])); print(v,a)
w=max(r.shape[1] for r in R); [cv2.imwrite(f'ov_{i}.png',r) for i,r in enumerate(R)]
