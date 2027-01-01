exec(open('wheel.py').read().split("print('before'")[0])
q=pickle.load(open('work/ov/wheel.pkl','rb')); P=[]
for f in glob.glob(S+'*.stl'):
    n=os.path.basename(f)[:-4]; m=trimesh.load(f); P.append((pose(q,m.vertices+WH),m.faces,ICOL.get(n,'333333')))
overlay(cv2.imread('work/ov/4k7bmy.png'),C['dv'],P,'work/ov/N_wh.png')
