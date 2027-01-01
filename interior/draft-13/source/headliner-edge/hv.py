from bp import *; from od2 import cam
import sys
def edges(m,c4,shape,ang=.35):
    q=pr(c4,m.vertices); z=np.zeros(shape,np.uint8); C=c4[3:6]; fn=m.face_normals; vis=((m.triangles_center-C)*fn).sum(1)<0
    a=m.face_adjacency; A=m.face_adjacency_angles; v=vis[a]; k=(v[:,0]!=v[:,1])|((A>ang)&v.all(1)); return q[m.face_adjacency_edges[k]]
def draw(ph,c4,items,out,x0,y0,x1,y1,s,gm=.5):
    im=cv2.imread(f'work/priv13/{ph}.jpg'); im=(255*(im/255.)**gm).astype('uint8'); z=cv2.resize(im[y0:y1,x0:x1],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); raw=z.copy()
    for m,c,a in items:
        m=m.copy(); m.merge_vertices(digits_vertex=4)
        for e in edges(m,c4,z.shape[:2],a): cv2.line(z,*[tuple(int(v) for v in np.round((p-[x0,y0])*s*8)) for p in e],c,1,cv2.LINE_AA,3)
    cv2.imwrite(out,np.vstack([raw,z]))
if __name__=='__main__':
    h=trimesh.load('new/coat_hook.stl'); e=trimesh.load('new/headliner_side_edge.stl'); hm,em=[L('new/'+n+'.stl') for n in('coat_hook','headliner_side_edge')]
    hc=trimesh.load(A+'headliner_corner_cover.stl'); gh=trimesh.load(A+'roof_grab_handle.stl')
    draw('0442',C4,[(hm,(0,0,255),.4),(em,(0,255,0),.5),(L(A+'headliner_corner_cover.stl'),(255,0,255),.5),(gh,(255,255,0),.5)],'work/priv13/hv1.png',1130,20,1940,140,2)
    draw('0484',cam('0484'),[(h,(0,0,255),.4),(e,(0,255,0),.5),(hc,(255,0,255),.5)],'work/priv13/hv2.png',640,0,1040,170,3.5)
