import ffd,sys,pickle,trimesh,numpy as np; sys.modules['__main__'].Lat=ffd.Lat
L=pickle.load(open('ffd.pkl','rb'))
for n in sys.argv[1:]:
    m=trimesh.load(f'dashboard/stl/{n}.stl'); m.merge_vertices(digits_vertex=4); print(n,m.is_watertight,len(m.faces),end=' '); v,f=trimesh.remesh.subdivide_to_size(m.vertices,m.faces,12) if False else (m.vertices,m.faces)
    for _ in range(3):   # split all edges longer than 12 mm, conforming
        q=trimesh.Trimesh(v,f,process=False); e=q.edges_unique; l=q.edges_unique_length; 
        if l.max()<14: break
        lm=l>12; idx=-np.ones(len(e),int); idx[lm]=len(v)+np.arange(lm.sum()); mid=(v[e[lm,0]]+v[e[lm,1]])/2; fe=q.faces_unique_edges; F=[]
        for t,(a,b,c) in zip(fe,f):
            x,y,z=idx[t]   # ab, bc, ca
            P=[a]+([x] if x>=0 else [])+[b]+([y] if y>=0 else [])+[c]+([z] if z>=0 else [])
            k=len(P)
            if k==3: F.append(P)
            elif k==6: F+=[[a,x,z],[x,b,y],[z,y,c],[x,y,z]]
            elif k==4:
                i=[j for j,p in enumerate(P) if p in(x,y,z) and p>=0 and p>=len(v)][0]; F+=[[P[i],P[(i+1)%4],P[(i+2)%4]],[P[i],P[(i+2)%4],P[(i+3)%4]]]
            else:
                M=[j for j,p in enumerate(P) if p>=len(v)]; i,j=M; 
                if (j-i)%5==2: pass
                else: i,j=j,i
                F+=[[P[i],P[(i+1)%5],P[j]],[P[i],P[j],P[(j+1)%5]],[P[i],P[(j+1)%5],P[(j+2)%5]]]
        v=np.vstack([v,mid]); f=np.array(F)
    w=trimesh.Trimesh(L(v),f,process=False); w.merge_vertices(digits_vertex=5); print(w.is_watertight,len(w.faces),round(m.volume/1e3,1),round(w.volume/1e3,1)); w.export(f'n6/{n}.stl')
    if n in('driver_cover','passenger_cover'):
        sg=1 if n[0]=='d' else -1; v=w.vertices.copy(); hi=1050 if sg>0 else 992; ys=np.arange(892 if sg>0 else 868,hi,4.); X=np.array([(v[abs(v[:,1]-y)<5][:,0]*sg).max() for y in ys]); X=np.maximum(np.maximum(X,np.r_[X[1:],X[-1]]-1.5),np.r_[X[0],X[:-1]]-1.5); X=np.convolve(np.pad(X,1,mode='edge'),np.ones(3)/3,'valid'); c=np.polyfit(ys,X,2 if sg>0 else 1); g0=X-np.polyval(c,ys)
        e=np.interp(v[:,1],ys,X); d=np.clip((e-v[:,0]*sg)/90,0,1); v[:,0]-=sg*(1-d)**2*(1+2*d)*np.interp(v[:,1],ys,g0)*np.clip((v[:,1]-(ys[0]-30))/30,0,1)*np.clip((ys[-1]+30-v[:,1])/30,0,1); w=trimesh.Trimesh(v,w.faces,process=False); w.export(f'n6/{n}.stl'); print('ends',w.is_watertight)
