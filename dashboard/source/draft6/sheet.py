import cv2,numpy as np,sys
for k in sys.argv[1:]:
    a=cv2.imread(f'work/ov/N_{k}.png'); h=a.shape[0]//3; b=np.hstack([a[h:2*h],a[2*h:]]); s=1900/b.shape[1]; cv2.imwrite(f'work/ov/v_{k}.png',cv2.resize(b,None,fx=s,fy=s,interpolation=cv2.INTER_AREA))
