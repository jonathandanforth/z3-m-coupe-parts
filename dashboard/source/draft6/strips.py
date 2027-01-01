import cv2,numpy as np,sys
W=[]
B=dict(sj=(.1,.5,.97,.75),qx=(.05,.55,.97,.82),ff=(.62,.3,1,.55),ta=(0,0,1,1))
for a in sys.argv[1:]:
    k,*b=a.split(':'); box=tuple(map(float,b[0].split(','))) if b else B[k]; im=cv2.imread(f'work/ov/v_{k}.png'); w2=im.shape[1]//2
    for z,g in((im[:,:w2],.5),(im[:,w2:],.5)):
        h,w=z.shape[:2]; c=z[int(box[1]*h):int(box[3]*h),int(box[0]*w):int(box[2]*w)]; c=(255*(c/255)**g).astype(np.uint8); W.append(cv2.resize(c,(1200,int(c.shape[0]*1200/c.shape[1])),interpolation=cv2.INTER_CUBIC))
cv2.imwrite('work/ov/gl.png',np.vstack(W))
