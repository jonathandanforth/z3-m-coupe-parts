import numpy as np,cv2,trimesh,glob,sys,json
z=np.load('m-coupe-master/source/cargo/cargo.npz'); T=cv2.Rodrigues(z['rt'][:3])[0]; tr=z['rt'][3:]; V=list(z['V'])
im={}
for f in glob.glob('th/*'):
    i=cv2.imread(f)
    if i is not None and i.shape[:2]==(1512,2016): im[f[3:11]]=i
def pj(v,P): c=z['cc'][V.index(v)]; q=((np.asarray(P,float)/10-tr)@T)@cv2.Rodrigues(c[:3])[0].T+c[3:]; return q[:,:2]/q[:,2:]*z['f'][1]+[1008,756]
if __name__=='__main__':
    print(list(im)); man=json.load(open('fin/parts.json')); out=[]
    P=np.array([[x,y,zz] for x in(-665,665) for y in(900,1120) for zz in(690,900)]); 
    for v in('7812','7813'): print(v,pj(v,P).round().tolist())
    for k,i in im.items(): cv2.imwrite(f'th/full_{k}.jpg',cv2.resize(i,None,fx=.5,fy=.5))
