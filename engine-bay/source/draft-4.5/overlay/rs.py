import sys;sys.path.insert(0,'project/w/s2')
from rcam import *
import persp
v=np.load('project/w/s2/camr2p.npy');box=tuple(map(int,sys.argv[2].split(',')));s=float(sys.argv[3])
P=pv.Plotter(off_screen=True,window_size=(int((box[2]-box[0])*s),int((box[3]-box[1])*s)),lighting='none')
P.add_mesh(persp.scanmesh('car3.npz',True),texture=pv.Texture(persp.tex('n')),lighting=False);P.set_background('#1c1e22');cam(P,942,935,v,box,s)
Image.fromarray(P.screenshot(return_img=True)[...,:3]).save(sys.argv[1])
