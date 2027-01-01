import sys;sys.argv=['x','440','150','680','200','2','work/_x.png']
exec(open('red5.py').read().split("if __name__")[0].split("x0,y0,w,h,S=")[0]);exec("def px(X):\n    c=(np.atleast_2d(X)-C)@R.T;a=c[:,:2]/c[:,2:];s=1+p_[7]*(a**2).sum(1);return p_[6]*a*s[:,None]+[q['W']/2,q['H']/2]")
from scipy.optimize import least_squares
from move5 import L
from lo import CARV
m=trimesh.load('project/w/d3/stl/crank-pulley.stl');v=L(m.vertices);r=np.hypot(v[:,1],v[:,2]);k=r>95;print('ring u',v[k][:,0].min().round(1),v[k][:,0].max().round(1),'r max',r.max().round(2))
big=cv2.resize(I[149:349,440:1120],None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC);big=(255*(big/255.)**.6).astype('u1');cv2.imwrite('work/rg.png',big[440:660,920:1640])
np.savez('red_cam.npz',R=R,C=C,p=p_)
