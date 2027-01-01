"""photo R with the outlines of parts drawn over it: ovr.py out box scale part=color ..."""
import sys;sys.path.insert(0,'project/w/s2')
from camr import proj
import numpy as np,trimesh,os
from PIL import Image,ImageDraw
from scipy.spatial.transform import Rotation as Ro
def lines(m,v,ang=25):
    e=np.array(v[4:7]);c=m.triangles_center;fr=((c-e)*m.face_normals).sum(1)<0;A=m.face_adjacency;E=m.face_adjacency_edges;s=(fr[A[:,0]]!=fr[A[:,1]]);h=(m.face_adjacency_angles>np.radians(ang))&(fr[A[:,0]]|fr[A[:,1]]);return E[s],E[h&~s]
def draw(out,box,s,L,cam='camr',img='work/web/ru.png',D='project/w/d3/stl/',crease=True,pj=proj):
    v=np.load('project/w/s2/'+cam+'.npy') if isinstance(cam,str) else cam;im=Image.open(img).convert('RGB').crop(box);im=im.resize((int(im.width*s),int(im.height*s)),3);a=im.copy();d=ImageDraw.Draw(im)
    for n,c in L:
        m=trimesh.load(n if '/' in n else D+n+'.stl');uv=(pj(v,m.vertices)-box[:2])*s;S,H=lines(m,v)
        if crease:
            for e in H:d.line((*uv[e[0]],*uv[e[1]]),fill=c,width=1)
        for e in S:d.line((*uv[e[0]],*uv[e[1]]),fill=c,width=2)
    o=Image.new('RGB',(im.width*2+6,im.height));o.paste(a,(0,0));o.paste(im,(im.width+6,0));o.save(out);print(o.size)
if __name__=='__main__':
    box=tuple(map(int,sys.argv[2].split(',')));draw(sys.argv[1],box,float(sys.argv[3]),[q.split('=') for q in sys.argv[4:]])
