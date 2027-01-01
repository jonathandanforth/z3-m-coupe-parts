import sys; from t3 import *
import trimesh
D=sys.argv[2] if len(sys.argv)>2 else 'out'
def A_():
    return acts()
if __name__=='__main__':
    ph=cv2.imread(PHOTO)[...,::-1]; z=shot(acts(('side_vent_left','light_switch','side_vent_right','center_vent','instrument_cluster'))); np.save('work/ph/render.npy',z)
    T=dict(hood=(330,520,560,280),gaugeR=(760,520,260,340),low=(130,740,520,180),ctr=(860,640,440,240),seamP=(1180,470,560,300),endR=(1560,560,260,220),endL=(130,560,260,320),low2=(560,740,400,160))
    ga=lambda im:cv2.LUT(im,(255*(np.arange(256)/255)**.55).astype(np.uint8))
    for n,(x,y,w,h) in T.items():
        k=1000/w; f=lambda im:cv2.resize(im[y:y+h,x:x+w],(1000,int(h*k)),interpolation=cv2.INTER_CUBIC); cv2.imwrite(f'work/ph/T_{n}.jpg',np.hstack([ga(f(ph)),f(z)])[...,::-1])
    cv2.imwrite('work/ph/full.jpg',np.vstack([ga(ph)[430:930,80:1880],z[430:930,80:1880]])[...,::-1])
