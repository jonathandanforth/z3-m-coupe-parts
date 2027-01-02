"""Cargo side flap knob (BMW 51468401895), sized from the owner's photo of five loose ones on the 250 x 180 mm grid sheet.
Axis = Z: head on top, tip down. Width of the barbs = X, thickness = Y. Sizes in mm.  python3 knob.py outdir"""
import cadquery as cq, sys
D_HEAD=18.4; T_HEAD=3.2; R_EDGE=1.4; COIN_W=1.6; COIN_D=1.2      # head
L=22.1                                                          # underside of the head to the tip
W_TIP=6.3; W_ROOT=4.2; THICK=3.6; PITCH=1.70; N=8; LEAD=3.35; W_END=3.3   # barbed shank
NECK_L=4.9; NECK_W=6.7
WIN_W=2.4; WIN_END=2.2; WIN_D=1.4                                # pocket in both flat faces, leaves a 0.8 mm web
def knob():
    head=cq.Workplane('XY').circle(D_HEAD/2).extrude(T_HEAD).faces('>Z').edges().fillet(R_EDGE).faces('<Z').edges().chamfer(0.3)
    head=head.cut(cq.Workplane('XY').box(D_HEAD+2,COIN_W,COIN_D*2).translate((0,0,T_HEAD)))
    # right half outline, from the tip up; z measured from the tip, then moved below the head
    p=[(0,0),(W_END/2,0),(W_TIP/2-.0,LEAD)]
    for i in range(N-1):
        z=LEAD+i*PITCH; p+=[(W_ROOT/2,z+.25),(W_TIP/2,z+PITCH)]
    z=LEAD+(N-1)*PITCH; p+=[(W_ROOT/2,z+.25),(NECK_W/2,L-NECK_L),(NECK_W/2,L+.5),(0,L+.5)]
    q=[a for i,a in enumerate(p) if i==0 or a!=p[i-1]]
    half=cq.Workplane('XZ').polyline(q).close().extrude(THICK/2,both=True)
    sh=half.union(half.mirror('YZ')).translate((0,0,-L))
    sh=sh.edges('<Z and |X').chamfer(0.6)
    win=cq.Workplane('XY').box(WIN_W,WIN_D*2,L-NECK_L-WIN_END,centered=(True,True,False)).edges('|Y').fillet(.5)
    sh=sh.cut(win.translate((0,THICK/2,-L+WIN_END))).cut(win.translate((0,-THICK/2,-L+WIN_END)))
    return head.union(sh)
if __name__=='__main__':
    k=knob(); o=sys.argv[1]; assert k.solids().size()==1 and k.val().isValid()
    cq.exporters.export(k,o+'/cargo-flap-knob-51468401895.step'); cq.exporters.export(k,o+'/cargo-flap-knob-51468401895.stl',tolerance=.01,angularTolerance=.1)
    print(k.val().BoundingBox().zlen,k.val().Volume())
