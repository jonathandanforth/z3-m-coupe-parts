import cv2,sys
# crop.py name x0 y0 x1 y1 scale out : crop with a labelled grid in photo pixels
n,x0,y0,x1,y1,s,o=sys.argv[1],*map(int,sys.argv[2:6]),float(sys.argv[6]),sys.argv[7]
a=cv2.imread(n if '/' in n else f'work/ov/{n}.png')[y0:y1,x0:x1]; a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); g=int(sys.argv[8]) if len(sys.argv)>8 else 50
a=cv2.convertScaleAbs(a,alpha=1.25,beta=18)
for x in range((x0//g+1)*g,x1,g): X=int((x-x0)*s); cv2.line(a,(X,0),(X,a.shape[0]),(0,200,255),1); cv2.putText(a,str(x),(X+2,12),0,.42,(0,255,0),1)
for y in range((y0//g+1)*g,y1,g): Y=int((y-y0)*s); cv2.line(a,(0,Y),(a.shape[1],Y),(0,200,255),1); cv2.putText(a,str(y),(2,Y-2),0,.42,(0,255,0),1)
cv2.imwrite(o,a)
