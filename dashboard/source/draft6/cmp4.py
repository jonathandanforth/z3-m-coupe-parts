from t3 import *; import glob
man=json.load(open('out/parts.json'))
def A():
    o=[]
    for n,m in man.items():
        for i in range(m['n']): s=trimesh.load(f'out/{n}.{i}.stl'); o.append(actor(s.vertices,s.faces,{'232528':'54585e','1b1c1f':'3a3d42','26282b':'5a5e64'}.get(m['col'],m['col'])))
    return o
B=A(); S=(1000,640)
g=lambda k:cv2.imread(glob.glob(f'work/bat/*{k}*')[0])[...,::-1]
pad=lambda im:cv2.resize(im,S,interpolation=cv2.INTER_AREA)
r=[pad(g('sjans1')[52:856]),shot(B,((-330,1800,1120),(-330,950,770)),S,fov=50),pad(g('riycz7')[200:720,0:1210]),shot(B,((325,1500,900),(322,1030,828)),S,fov=43),pad(g('ta1w5f')[52:856]),shot(B,((575,1500,850),(575,960,765)),S,fov=20)]
cv2.imwrite('work/ph/cmp4.png',np.vstack([np.hstack(r[k:k+2]) for k in(0,2,4)])[...,::-1])
