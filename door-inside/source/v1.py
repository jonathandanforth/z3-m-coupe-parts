from look import *
m=trimesh.load('work/w/out/door_shell.stl');sk=trimesh.load('work/w/m/Door_left.stl')
im=photo_view([(m,'8a9098',1.),(sk,'2a2c33',1.)],'a',0,(1536,2048),.75); ph=cv2.resize(cv2.imread('work/w/photo.png'),None,fx=.75,fy=.75)
cv2.imwrite('work/w/v1.png',np.hstack([ph[150:1300,420:1080],im[150:1300,420:1080]]))
