import sys,pickle,trimesh,numpy as np,cv2,ffd
sys.modules['__main__'].Lat=ffd.Lat; L=pickle.load(open('ffd.pkl','rb'))
def wm(f): m=trimesh.load(f); m.merge_vertices(digits_vertex=4); m=m.subdivide_to_size(6) if 0 else m; m.vertices=L(np.asarray(m.vertices)); return m
if __name__=='__main__':
    m=wm('dashboard/stl/instrument_tunnel.stl'); print(m.bounds.round(0).tolist())
    im=np.full((1000,1900,3),255,'u1')
    def dr(m,y,c):
        s=m.section(plane_normal=[0,1,.1],plane_origin=[335,y,813])
        if s is None: return
        for q in s.discrete: cv2.polylines(im,[np.c_[950-(q[:,0]-335)*5,500-(q[:,2]-813)*5].astype(int)],False,c,2)
    for y,c in((1050,(0,0,0)),(1062,(255,0,0)),(1080,(0,180,0)),(1100,(0,0,255))): dr(m,y,c)
    d=trimesh.load('w6/dash_driver_cover.stl'); dr(d,1080,(120,220,120)); dr(d,1100,(150,150,255)); dr(d,1110,(200,100,200)); dr(d,1062,(255,180,180))
    H=[(0,62),(50,57),(100,39),(140,17),(158,-1),(166,-20),(163,-38),(150,-50),(125,-56),(0,-56)]
    P=np.array([(950+u*5,500-v*5) for u,v in H]+[(950-u*5,500-v*5) for u,v in H[::-1]]).astype(int); cv2.polylines(im,[P],True,(0,140,255),3)
    cv2.imwrite('work/ov/tun.png',im)
