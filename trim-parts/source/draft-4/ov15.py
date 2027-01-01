from sec import *; import glob,sys
G=(0,1,.3);O='n5/out/'
L=['luggage_cover_cassette','luggage_cover_lip','luggage_cover_lip_bar','luggage_net_bar','luggage_cover_end_left','luggage_cover_end_right','amplifier_cover','amplifier_cover_plate','subwoofer_cover','subwoofer_grille']
ms=[(O+'trim_'+n+'.stl',G if i%2 else (1,.8,0)) for i,n in enumerate(L)]
P=[(n,(.6,.7,1)) for n in glob.glob('nb3/cabin-lining__Padded_side_trim*')]
def sh(c): f,r,t=c; return f,r,t+ovt.Ro.from_rotvec(r).as_matrix()@np.array([dx,0,0])
if __name__=='__main__':
    ovt.draw('ref/bat/L015.jpg',sh(c1),ms,'ovl/n15.png',crop=(250,60,1680,480),scale=1.35,lw=1.1,side=True,ang=30)
    M=ms[:1]+ms[3:6]
    ovt.draw('ref/bat/L018.jpg',sh(c2),M,'ovl/n18.png',crop=(100,300,1750,600),scale=1.2,lw=1.1,side=True,ang=30)
