from cws import *
v=np.load('project/w/s2/camr2p.npy');pv8=v[:8];cR=v[8:10]
def rayz(px,z):
    o,d=ray(pv8,px,cR);return o+d*((z-o[2])/d[:,2])[:,None]
if __name__=='__main__':
    # name, photo R pixel (ru.png), loose cover x,y,z
    L=[('clip RO',67.5,26,*C['right-outer']),('clip R3',283,63.5,*C['right-3']),('clip Ri',433,68,*C['right-inner']),('clip Li',550,68.5,*C['left-inner']),('clip L3',697.5,67.5,*C['left-3']),
     ('open R rear corner',102,46,-556,697,800),('open R front corner',102,96,-546,640,785),('closed R rear right',306,79,-258,640,826),('closed R tip',283,152,-283,503,790),('closed R rear left',238,73,-355,640,812),
     ('tray wing R',370,111,-170,574,805),('tray wing L',616.5,117.5,172,569,805),('tray rim R corner',389,113,-139,570,801),('tray rim L corner',592,115,140,571,801),('tray rear rim mid',480,89,0,594,826),
     ('closed L outer',756,95,365,605,797),('open L inner front',776,100,392,612,797),('cap R',68,97,-599,657,770)]
    U=np.array([l[1:3] for l in L]);X=np.array([l[3:6] for l in L],float);print(pv8.round(1),cR)
    u=proj(pv8,X,cR)
    for l,a,b in zip(L,U,u):print('%-20s photo %6.1f %6.1f model %6.1f %6.1f  d %5.1f %5.1f'%(l[0],*a,*b,*(b-a)), rayz(a,l[5])[0].round(0)[:2]-np.array(l[3:5]).round(0))
    for n,px in (('seal rear edge mid',(480,150)),('seal rear mid x450',(450,151)),('seal bead',(450,158)),('seal front',(450,172)),('strip bottom',(450,187))):print(n,[ (z,rayz(px,z)[0][:2].round(0).tolist()) for z in(770,785,800,815)])
