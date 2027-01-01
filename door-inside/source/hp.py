import sys;sys.argv=['x'];sys.path[:0]=['work/w/ov','work/w/src','work/w']
from rend import *
z=np.load('work/w/ov/cams7_good.npz')
CC=dict(a=(768,1024),b=(1024,682.5),c=(1024,682.5),d=(768,1024),h=(1024,768))
def pj(p,P,c): q=R.from_rotvec(p[:3]).apply(np.atleast_2d(P)-[740,1385,560])+p[3:6]; return q[:,:2]/q[:,2:]*p[6]+c
def draw(k,box,K,name,pins):
    im=photo(k,1); P=pj(z[k],np.array(box,float),CC[k]); a=np.maximum(P.min(0)-30,0).astype(int); b=P.max(0).astype(int)+30
    c=cv2.resize(im[a[1]:b[1],a[0]:b[0]],None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); outs=[c.copy()]
    t=np.linspace(0,2*np.pi,60)
    for (X,Y),col in pins:
        o=c.copy()
        for zc in(423.,675.):
            for rr in(5.5,9.3):
                for dz in(-13.5,9.5):
                    q=np.c_[X+rr*np.cos(t),Y+rr*np.sin(t),np.full(60,zc+dz)]; u=((pj(z[k],q,CC[k])-a)*K).astype(np.int32); cv2.polylines(o,[u],True,col,1,cv2.LINE_AA)
        cv2.putText(o,f'{X:.0f}/{Y:.0f}',(10,30),0,.9,(255,0,255),2); outs.append(o)
    for n in('door_hinge_door_half','door_hinge_clamp_plates','door_hinge_nuts'):
        m=trimesh.load(f'out/stl/{n}.stl'); e=m.face_adjacency_edges[m.face_adjacency_angles>.5]
        for A,B in zip(((pj(z[k],m.vertices[e[:,0]],CC[k])-a)*K).astype(int),((pj(z[k],m.vertices[e[:,1]],CC[k])-a)*K).astype(int)): cv2.line(outs[1],tuple(map(int,A)),tuple(map(int,B)),(255,255,0),1,cv2.LINE_AA)
    cv2.imwrite(name,np.hstack(outs)); print(name,a,K,outs[0].shape)
pins=[((755,846),(255,0,255)),((762,856),(255,0,0))]
if __name__=='__main__':
    draw('h',[(760,895,455),(760,895,385),(760,825,455),(760,825,385)],1.6,'edge/ph.png',pins)
    draw('b',[(740,930,720),(740,930,380),(760,800,720),(760,800,380)],4,'edge/pb.png',pins[:1])
    draw('c',[(740,930,720),(740,930,380),(760,800,720),(760,800,380)],4,'edge/pc.png',pins[:1])
