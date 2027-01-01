import sys;sys.path.insert(0,'project/w/s2')
from orth import *
import trimesh
from PIL import Image,ImageDraw
def go(out,x0,x1,y0,y1,parts,W=1400,zmax=900,ang=25):
    I=view('car3.npz','top',x0,x1,y0,y1,[lambda q:q[:,2]<zmax],W=W);im=I if isinstance(I,Image.Image) else Image.fromarray(I);a=im.copy();d=ImageDraw.Draw(im);k=W/(x1-x0)
    px=lambda p:np.c_[(x1-p[:,0])*k,(p[:,1]-y0)*k]
    for n,c in parts:
        m=trimesh.load(n if '/' in n else 'project/w/d3/stl/'+n+'.stl');fr=m.face_normals[:,2]>0;A=m.face_adjacency;E=m.face_adjacency_edges;s=fr[A[:,0]]!=fr[A[:,1]];h=(m.face_adjacency_angles>np.radians(ang))&(fr[A[:,0]]|fr[A[:,1]]);u=px(m.vertices)
        for e in E[s|h]:d.line((*u[e[0]],*u[e[1]]),fill=c)
    o=Image.new('RGB',(im.width*2+6,im.height));o.paste(a,(0,0));o.paste(im,(im.width+6,0));o.save(out);print(o.size)
if __name__=='__main__':
    a=sys.argv;go(a[1],*map(float,a[2].split(',')),[q.split('=') for q in a[3:]])
