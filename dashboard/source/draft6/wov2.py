exec(open('wheel.py').read().split("A=np.radians(")[0])
q=pickle.load(open('work/ov/wheel_sw_left_k0.pkl','rb')); c=pickle.load(open('work/ov/sw_left_k0.pkl','rb')); P=[]
for f in glob.glob(S+'*.stl'):
    n=os.path.basename(f)[:-4]; m=trimesh.load(f); P.append((pose(q,m.vertices+WH),m.faces,ICOL.get(n,'333333')))
im=cv2.imread('work/ov/sw.png'); im=np.clip(255*(im/255.)**.6,0,255).astype('uint8'); overlay(im,c,P,'work/ov/N_whs.png'); print([os.path.basename(f)[15:-4] for f in glob.glob(S+'*.stl')])
