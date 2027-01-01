import sys; sys.path.insert(0,'work/w/b1311')
from col1311 import *
g=sys.argv[1]
if g=='A1':
    for n in('turn_signal_stalk','wiper_stalk','cruise_control_stalk','stalk_markings','stalk_window_plates','ignition_ring_antenna','ignition_switch','column_cover_clips','ignition_lock','ignition_lock_cylinder'): save(n,[MA*s for s in rd(n)])
if g=='A2':
    for n in('steering_column_cover_upper','steering_column_cover_lower'): save(n,[MA*s for s in rd(n)])
if g=='B':
    CV=[max((MA*s for s in rd('steering_column_cover_'+k)),key=lambda q:q.volume) for k in('lower','upper')]; big=lambda s:max(s.solids(),key=lambda q:q.volume)
    def inside(p):
        for c in CV: p=big(p-c)
        return p
    # jacket tube: lower end on the firewall bearing, upper end 10 mm further from the wheel than before, as the covers
    F=-430.+ (0) ; ax=K2
    import numpy as np
    zF=-(W0[1]-608.)/math.cos(math.radians(LEAN))/math.cos(math.radians(YAW))+286          # where the axis meets the bulkhead
    print('bulkhead at column z',round(zF,1))
    zu=76.
    jk=Pos(0,0,zF+5)*Cylinder(21,zu-zF-5,align=B0)-Pos(0,0,zF-30)*Cylinder(18.6,700,align=B0); jk+=Pos(0,0,zF)*(Cylinder(24.5,16,align=B0)-Cylinder(18.6,20,align=B0)); jk+=Pos(0,0,-60)*(Cylinder(22.6,8,align=B0)-Cylinder(18.6,8,align=B0)); jk-=Pos(0,-21,-200)*Box(9,12,46)+Pos(0,21,60)*Cylinder(4,20,rotation=(90,0,0))
    save('steering_column_tube',K2*big(jk))
    oz=-430.
    save('steering_column_floor_bearing',[K2*Pos(0,0,zF-12-oz)*K.inverse()*s for s in rd('steering_column_floor_bearing')])
    save('steering_contact_ring',[MB()*s for s in rd('steering_contact_ring')]); save('steering_column_spring',[MB()*s for s in rd('steering_column_spring')])
    br=sorted(rd('steering_spindle_bearings'),key=lambda s:(K.inverse()*s).center().Z); print('bearings at',[round((K.inverse()*s).center().Z) for s in br]); z0=[(K.inverse()*s).center().Z for s in br]
    save('steering_spindle_bearings',[K2*Pos(0,0,zF+12-z0[0])*K.inverse()*br[0],MB()*br[1]])
    rg=sorted(rd('steering_spindle_rings'),key=lambda s:(K.inverse()*s).center().Z); save('steering_spindle_rings',[K2*Pos(0,0,zF+12-z0[0])*K.inverse()*rg[0],MB()*rg[1]])
    ca=Pos(0,0,142+10)*extrude(RectangleRounded(68,60,8),6)+Pos(0,0,148+10)*Cylinder(24,20,align=B0); ca-=Pos(0,0,140)*Cylinder(17.6,70,align=B0); ca=inside(K2*one(ca)); 
    A_=lambda n:[MA*s for s in rd(n)]
    for s in A_('steering_lock_housing')+A_('ignition_lock')+A_('turn_signal_stalk')+A_('wiper_stalk')+A_('cruise_control_stalk'): ca=big(ca-s)
    save('column_switch_carrier',ca)
    sw=[]
    for s in A_('column_switches'):
        q=s-ca-K2*Pos(0,0,100)*Cylinder(24.6,120,align=B0); q=big(q); sw.append(inside(q)); print('switch block',round(s.volume),'->',round(sw[-1].volume))
    save('column_switches',sw)
    lh=max(A_('steering_lock_housing'),key=lambda q:q.volume); lh=big(lh+K2*Pos(DX,DY,DZ)*(Pos(0,0,16)*Cylinder(25.5,62,align=B0)+Pos(0,-1,78)*Cylinder(23.5,24,align=B0))+K2*Pos(0,0,6)*Cylinder(25.5,84,align=B0)); lh=big(lh-K2*Pos(0,0,-60)*Cylinder(21.3,260,align=B0))
    for n in('ignition_lock','ignition_switch','ignition_lock_cylinder'):
        for s in A_(n): lh=big(lh-s)
    lh=big(lh-ca); lh=inside(lh); save('steering_lock_housing',lh)
    bk=big(Compound(children=[MB()*s for s in rd('steering_column_bracket')])); bk=big(bk-lh); save('steering_column_bracket',bk)
