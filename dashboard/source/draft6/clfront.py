from t3 import *; import cv2,glob
O,x,y,n=np.load('cb/frame.npy'); M=np.array([x,-n,y])  # driver's view: looks from +Y
c={'instrument_cluster':'3a3b40','cluster_face':'6b6c70','cluster_rings':'d4d6d8','cluster_markings':'f0efe9','cluster_needles':'e0412c','cluster_blue_marks':'2f7fc4','cluster_knob':'55565a'}
import sys
A=[]
ex=sys.argv[1:] 
for f in sorted(glob.glob('fin/*.stl'))+ex:
    k=f.split('/')[-1].split('.')[0]
    if (k.startswith('cluster') or k=='instrument_cluster') and k!='cluster_lens' or f in ex: s=trimesh.load(f); A.append(actor((s.vertices-O)@M.T,s.faces,c.get(k,'7a7b80')))
cv2.imwrite('work/gb/fr.png',shot(A,((0,900,120),(0,0,58),(0,0,1)),(1640,750),fov=9.6)[...,::-1])
