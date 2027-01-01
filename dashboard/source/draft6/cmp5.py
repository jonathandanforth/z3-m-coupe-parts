from cmp4 import *
cen=g('ffqfbq')[150:345,415:860]
r=[pad(g('sjans1')[170:480,620:1080]),shot(B,((-500,1500,860),(-540,940,772)),S,fov=20),pad(g('ta1w5f')[52:856]),shot(B,((575,1500,850),(575,960,765)),S,fov=20),pad(cen),shot(B,((0,1700,860),(0,1070,785)),S,fov=22)]
cv2.imwrite('work/ph/cmp5.png',np.vstack([np.hstack(r[k:k+2]) for k in(0,2,4)])[...,::-1])
