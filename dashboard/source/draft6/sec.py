import trimesh,numpy as np,json,cv2,glob,sys
M4=np.eye(4);M4[:3]=np.array(json.load(open('seat.json')))
z=np.load('scan/align.npz');s=list(trimesh.load('scan/stack.glb').geometry.values())[0];V=s.vertices;P=np.c_[-V[:,0],V[:,2],V[:,1]]*1035@z['R'].T+(np.array([-39,1429,482.])-1.035*(np.array([-39,1429,482.])-z['T'])); sc=trimesh.Trimesh(P,s.faces,process=False)
I='interior/stl/'; im=np.full((1100,1500,3),255,np.uint8); S=6; O=(960,830)
def draw(m,c,x,w=2):
    g=m.section([1,0,0],[x,0,0])
    if g is None:return
    for e in g.discrete:
        q=np.c_[(e[:,1]-O[0])*S,(O[1]-e[:,2])*S].astype(int); cv2.polylines(im,[q],False,c,w,cv2.LINE_AA)
x=float(sys.argv[1]); 
for n,c in(('dash_body',(0,0,220)),('center_vent',(220,100,0)),('center_duct',(200,160,0)),('gauge_backing',(160,0,160)),('driver_cover',(0,140,0)),('passenger_cover',(0,140,0)),('airbag_lid',(0,200,200))):
    for f in glob.glob(f'out/{n}.0.stl'): m=trimesh.load(f);m.apply_transform(M4);draw(m,c,x)
for n in('gauge_panel','radio','console_body'): draw(trimesh.load(I+n+'.stl'),(170,170,170),x)
for e in trimesh.intersections.mesh_plane(sc,[1,0,0],[x+7,0,0]):
    q=np.c_[(e[:,1]-O[0])*S,(O[1]-e[:,2])*S].astype(int); cv2.line(im,tuple(map(int,q[0])),tuple(map(int,q[1])),(0,0,0),3)
for i in range(0,250,10): cv2.putText(im,str(O[0]+i),(i*S,1090),0,.35,(0,0,0)) if i%20==0 else 0; cv2.putText(im,str(O[1]-i),(2,i*S+4),0,.35,(0,0,0)) if i%20==0 and i*S<1080 else 0
cv2.imwrite('work/ph/sec.png',im)
