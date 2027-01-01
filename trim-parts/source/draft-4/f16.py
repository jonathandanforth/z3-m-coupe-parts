import numpy as np,cv2,ovt
from f15 import W,H
D=491.8
# name: photo px, model point (deck level unless noted)
T={'plugTL':((1155,640),(174.5-30,2645)),'plugTR':((1108,646),(174.5,2645)),'plugBL':((1158,1118),(144.5,2931)),'plugBR':((1106,1122),(174.5,2931)),
'sock1':((1042,668),(207,2671)),'sock2':((1036,760),(210,2719)),'eye':((1030,872),(219,2782)),'eyeend':((1018,1112),(219,2920)),
'span1':((898,795),(304,2744)),'span2':((882,1042),(304,2878)),'pinTop':((945,722),(270,2697)),'pinBot':((922,1108),(270,2919)),'sdrBot':((820,1068),(341,2900)),'ring':((757,875),(373,2797)),
'tri':((943,1003),(360,2712)),'lat':((895,775),(312,2618))}
T.pop('tri');T.pop('lat')
if __name__=='__main__':
    n=list(T);uv=np.array([T[k][0] for k in n],float);X=np.array([[*T[k][1],D] for k in n],float)
    f,r,t,res=ovt.pnp(uv,X,W,H,f=1491.); 
    R=ovt.Ro.from_rotvec(r).as_matrix();C=-R.T@t;print('C',C.round(),'rms',np.sqrt((res**2).sum(1).mean()).round(1))
    def hit(px):
        d=R.T@np.array([(px[0]-W/2)/f,(px[1]-H/2)/f,1]);return C+(D-C[2])/d[2]*d
    for k in n: h=hit(T[k][0]);print(k,'photo mm',h[:2].round(0).tolist(),'model',T[k][1],'diff',(h[:2]-T[k][1]).round(0).tolist())
