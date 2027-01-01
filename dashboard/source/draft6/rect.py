from ov6 import *
def rect(k,o,ux,uy,w,h,S=10,g=10,fn=None):
    o,ux,uy=map(lambda q:np.array(q,float),(o,ux,uy)); ux/=np.linalg.norm(ux); uy-=ux*(uy@ux); uy/=np.linalg.norm(uy)
    x,y=np.meshgrid((np.arange(int(w*S))+.5)/S-w/2,h/2-(np.arange(int(h*S))+.5)/S); uv=proj(C[k],(o+x[...,None]*ux+y[...,None]*uy).reshape(-1,3)).reshape(*x.shape,2).astype('f4')
    r=cv2.remap(cv2.imread(f'work/ov/{F[k]}.png'),uv[...,0],uv[...,1],cv2.INTER_CUBIC); r=cv2.convertScaleAbs(r,alpha=1.5,beta=15)
    if g:
        for a in np.arange(-(w/2//g)*g,w/2,g): cv2.line(r,(int((a+w/2)*S),0),(int((a+w/2)*S),9999),(0,200,0) if a else (0,0,255),1)
        for a in np.arange(-(h/2//g)*g,h/2,g): cv2.line(r,(0,int((h/2-a)*S)),(9999,int((h/2-a)*S)),(0,200,0) if a else (0,0,255),1)
    if fn: cv2.imwrite(fn,r)
    return r
if __name__=='__main__':
    cv2.imwrite('work/ov/cv.png',np.vstack([rect(k,(0,1146,780),(-1,0,0),(0,0,1),240,100,8) for k in('ff','qx')]))
    SV=np.array([(-509,980,791),(-611,967,789),(-513,991,713),(-627,942,691)],float)+OFF; o=SV.mean(0)
    a=[rect(k,o,SV[1]-SV[0]+SV[3]-SV[2],SV[0]-SV[2]+SV[1]-SV[3],140,130,8) for k in('ff','qx')]
    LV=np.array([(550,1066,800),(636,1030,788),(632,1040,706),(505,1088,716)],float)+OFF; print(LV)
    b=[rect(k,LV[:3].mean(0)-[20,0,0],LV[0]-LV[1],LV[1]-LV[2],180,130,8) for k in('ta','bl')]
    cv2.imwrite('work/ov/sv.png',np.vstack([np.hstack(a),cv2.resize(np.hstack(b),(2240,810))]))
