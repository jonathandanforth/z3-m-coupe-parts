import cv2,numpy as np,sys
U='private/'
# tile-joint intersections read from displayed 2000px images: (px,py)->(col,row)
P={'a':('f79586b7-935078329_10245190115305428_3676354875902283625_n.jpg',2048/2000),
'b':('1c97a4cd-935078338_10245190114025396_4153012749290941357_n.jpg',2048/2000),
'd':('add364b3-31b7915a4ae02d0bb195b05910f2c43a8442baef.jpeg',2240/2000)}
def load(k): 
    im=cv2.imread(U+P[k][0]);return im
if __name__=='__main__':
    for k in P:
        im=load(k);print(k,im.shape)
        cv2.imwrite(k+'_small.png',cv2.resize(im,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
