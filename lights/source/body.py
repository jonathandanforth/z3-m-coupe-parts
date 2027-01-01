import pickle,trimesh,os
os.makedirs('work/w/body',exist_ok=True)
for t,k,v,f in pickle.load(open('work/w/ctx.pkl','rb')):
    if k in('body:hood','body:front_bumper','body:fender_tip','body:quarter','body:hatch','body:rear_bumper'):
        trimesh.Trimesh(v,f,process=False).export(f'work/w/body/{k[5:]}.stl')
