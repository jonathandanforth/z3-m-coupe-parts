# B.pkl again from the named modules, parts no longer listed dropped
import pickle,json,sys,trimesh,os
A=pickle.load(open('work/w/d11/B.pkl','rb')); O='work/w/out/'
for M in sys.argv[1:]:
    q=json.load(open(O+M+'.json')); nm={x['name'] for x in q}; A=[a for a in A if a[0].removesuffix('_R') not in nm]
    for x in q:
        g=trimesh.load(O+x['name']+'.stl'); A.append((x['name'],g,x['color']))
        if x['side']=='left' and not os.path.exists(O+x['name']+'_right.stl'): k=g.copy(); k.apply_scale([-1,1,1]); A.append((x['name']+'_R',k,x['color']))
A=[a for a in A if a[0]!='phone_connection_cover']; pickle.dump(A,open('work/w/d11/B.pkl','wb')); print(len(A))
