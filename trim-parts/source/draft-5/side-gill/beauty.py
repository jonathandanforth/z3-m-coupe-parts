from rend import *
import trimesh
def stl(n): m=trimesh.load(n); m.merge_vertices(digits_vertex=4); return m.vertices.view(np.ndarray),m.faces.view(np.ndarray)
it=[(*stl('out/trim_side_gill_body_left.stl'),'yellow'),(*stl('out/trim_side_gill_chrome_left.stl'),'chrome'),(*stl('out/trim_side_gill_black_left.stl'),'black')]+[(*mesh(f'clip_{k}.brep'),'grey') for k in('U1','U2','U3','L1','L2','L3')]
def look(eye,at,up,f,W,H):
    eye,at,up=map(np.array,(eye,at,up)); z=(at-eye)/np.linalg.norm(at-eye); x=np.cross(z,up); x/=np.linalg.norm(x); y=np.cross(z,x); R=np.array([x,y,z]); return render(it,R,-R@eye,f,np.array([W/2,H/2]),W,H,bg=(.97,.97,.97))
S=1; 
a=look([1700.,330,900],[790,572,655],[0,0,1],3100,2000,760); it0=it; 
b=look([-150.,480,420],[790,566,660],[0,0,1],3000,2000,860)
cv2.imwrite('bt.png',np.vstack([a,b]))

c1=look([500.,330,560],[785,395,655],[0,0,1],2600,1000,700); c2=look([1150.,330,760],[795,395,655],[0,0,1],2600,1000,700); c3=look([1150.,870,760],[795,770,660],[0,0,1],2600,1000,700); c4=look([500.,840,560],[785,770,655],[0,0,1],2600,1000,700)
cv2.imwrite('bz.png',np.vstack([np.hstack([c2,c1]),np.hstack([c3,c4])]))
