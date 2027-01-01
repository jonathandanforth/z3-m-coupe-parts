from lib import *
L0=rnd(outline('headlamp'),.8)                 # lens edge, as it fits the opening in the car body
LENS_DEPTH=15.
HC=(377.,575.,56.5); LC=(515.,573.,70.)        # high and low beam: centre x, z, radius of the clear window, off the flattened photo
def disc(c,g=0.): return Point(c[0],c[1]).buffer(c[2]+g,quad_segs=48)
def dee(c,zb,zt,g=0.): return disc(c,g).intersection(sbox(0,zb-g,900,zt+g))
IN=sq(L0,3.4)
WH=rnd(dee(HC,535.,608.).intersection(IN),1.5); WL=rnd(dee(LC,524.,608.).intersection(IN),1.5)
LH=affinity.scale(Point(376,579).buffer(1,48),13,17); import os
RIGHT=os.environ.get('SIDE')=='R'         # right lamp, drawn on the left: its low beam faces the same way as the left one's, so it is reversed here
FL_=lambda p: affinity.scale(p,-1,1,origin=(LC[0],0)) if RIGHT else p
LL=affinity.scale(Point(506,572).buffer(1,48),20,23)   # small lens areas in front of the bulbs
def arc3(a,b,c,n=40):
    a,b,c=map(np.array,(a,b,c)); A=np.array([b-a,c-a])*2; o=np.linalg.solve(A,[b@b-a@a,c@c-a@a]); r=np.linalg.norm(a-o); t=[np.arctan2(*(p-o)[::-1]) for p in (a,b,c)]; return o,r
_o,_r=arc3((582,603),(599,566),(578,521))
WT=rnd(IN.intersection(sbox(575,521.5,800,620)).difference(Point(*_o).buffer(_r,quad_segs=90)).buffer(-1.2),1.2)
TOPLINE=lambda x: 540 if x<345 else 597
TB=(636.,568.)                                  # turn signal bulb

def rim(x,z):   # how far the lens skirt reaches back: short along the top, long and wavy underneath (photo from below)
    w=np.clip((556-z)/22,0,1); w=w*w*(3-2*w); return LENS_DEPTH+w*(np.interp(x,[280,386,398,434,446,508,528,580,592,683,720],[24,26,24,8,8,26,26,8,8,26,26]))
YL=float(HL.y(LC[0]+LC[2]-1,LC[1]))+13+LC[2]**2/88; YH=float(HL.y(HC[0]+HC[2]-1,HC[1]))+13+HC[2]**2/88   # deepest point of each reflector (focal length 22)
INB=sq(L0,5.8)                                  # room inside the housing wall
ADJ={'a':(447.,597.,-518.,-446.),'b':(574.,595.,-508.,-446.),'c':(422.5,541.,-590.,-556.)}   # adjusters: x, z, front ball, housing wall
PIV=(430.,579.)
FS=(343.,455.,520.2,526.8)   # finely ribbed strip under the high beam
