from base import *
A='Door trim'; PH='traced from a photo of a matching M Coupe door, scaled to the master model\'s door'
D=lambda px,py:(1948-(px-25)*1.131,832-(py-160)*1.131)
T=lambda pts:[D(*p) for p in pts]
# main panel
o=T([(68,222),(400,244),(700,264),(985,276),(975,345),(958,400),(938,470),(915,540),(890,556),(600,556),(330,555),(275,543),(225,515),(180,475),(140,430),(105,375),(85,310)])
# the lower rear edge is one smooth curve
c_=np.array(o[10:]+[o[0]]); t_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c_,axis=0),axis=1))]; from scipy.interpolate import CubicSpline as _C
o=o[:10]+[tuple(p) for p in _C(t_,c_)(np.linspace(0,t_[-1],26))[:-1]]
main=prx(o,672,690); main=fil(main,main.edges().filter_by(Axis.X),7)
# armrest ledge: section swept along the door
def ledge(y0,y1,z0,z1,out):
    s=polyloft([[(674,y0,z0),(674,y0,z1),(674-out,y0,z1-4),(674-out,y0,z0+16)],[(674,y1,z0),(674,y1,z1),(674-out,y1,z1-4),(674-out,y1,z0+16)]]); return fil(s,s.edges(),7)
y0,z1=D(205,384); y1,z0=D(590,432); arm=ledge(y1,y0,z0,z1,60)
# map pocket: bulged shell, open at the top
pk=T([(640,446),(700,430),(800,428),(905,412),(938,398),(930,470),(908,520),(880,530),(740,522),(680,497)])
def pock(g,x0,x1):
    P=np.array(pk); c=P.mean(0); Q=c+(P-c)*(1-g/110.); return [(x0,*p) for p in P],[(x1,*q) for q in Q]
a,b=pock(8,674,640); pc=polyloft([a,b]); pc=fil(pc,pc.edges(),9)
ca=T([(662,436),(800,418),(918,396),(908,486),(880,500),(745,494),(695,476)]); cav=prx(ca,646,671); cav=fil(cav,cav.edges().filter_by(Axis.X),9)
up=prx(T([(655,445),(700,420),(800,416),(920,384),(925,330),(655,380)]),630,672)
pc=(pc-cav)-up
main=main+pc; main-=prx(T([(500,290),(595,290),(595,359),(500,359)]),600,700)
main=one(main); add('door_panel_main','Door panel, lower section with map pocket',A,main,'#28292b','vinyl over plastic','approximate',PH,side='left')
add('door_armrest','Door armrest',A,one(arm-main),'#26272a','vinyl over plastic','approximate',PH,side='left')
# upper roll along the window
ur=T([(25,162),(250,180),(500,194),(700,198),(820,184),(960,162),(982,178),(985,292),(860,286),(720,272),(400,254),(60,234)])
u=prx(ur,646,671.5); u=fil(u,u.faces().sort_by(Axis.X)[0].edges(),12); u=fil(u,u.edges().filter_by(Axis.X),5)
gr=T([(718,228),(750,206),(830,188),(912,166),(906,212),(903,254),(820,250),(752,245)])
rec=prx(gr,640,651,True); u-=rec; u-=bx(600,720,800,957,600,900); add('door_panel_upper','Door panel, upper roll',A,one(u),'#2a2b2d','vinyl over foam','approximate',PH,side='left')
C=np.array(gr); C=C.mean(0)+(C-C.mean(0))*.975; gp=prx([tuple(p) for p in C],648.6,651,True)
add('door_tweeter_grille','Door tweeter grille',A,one(gp-bx(600,720,800,958,600,900)),'#1a1b1c','ABS','approximate',PH+'. The tweeters are out of the owner\'s car',side='left')
# leather inserts
for nm,pts in(('rear',[(205,262),(470,276),(470,373),(300,380),(262,370),(238,340)]),('front',[(476,277),(668,288),(655,325),(640,352),(585,376),(476,374)])):
    i=prx(T(pts),664,673); i=fil(i,i.edges().filter_by(Axis.X),6); i=fil(i,i.faces().sort_by(Axis.X)[0].edges(),5)
    if nm=='front': i-=prx(T([(500,290),(595,290),(595,359),(500,359)]),600,700)
    add(f'door_insert_{nm}',f'Door leather insert, {nm}',A,one(i-main),'#303134','leather','approximate',PH,side='left')
fi=prx(T([(735,300),(860,302),(948,322),(936,372),(870,392),(700,398),(640,392),(690,350)]),668,673); fi=fil(fi,fi.edges().filter_by(Axis.X),7); add('door_insert_lower','Door insert above the pocket',A,one(fi-main),'#2c2d2f','vinyl','approximate',PH,side='left')
# inside handle
bz=prx(T([(503,293),(592,293),(592,356),(503,356)]),662,688); bz=fil(bz,bz.edges().filter_by(Axis.X),7); bz-=prx(T([(512,300),(583,300),(583,349),(512,349)]),655,684); add('door_handle_bezel','Inner door handle trim',A,one(bz),'#1b1c1e','ABS','approximate',PH,side='left')
hl=prx(T([(516,322),(580,328),(580,342),(560,347),(530,346),(516,344)]),665,671); hl=fil(hl,hl.edges(),2.2); add('door_handle_inner','Inner door handle, chrome',A,one(hl),'#d0d3d7','chromed plastic','approximate',PH+'. the owner has bought other handles, not shown yet',side='left')
# grab handle: leaves the panel at the top, bows into the cabin, lands on the armrest
g=[(668,)+D(682,292),(640,)+D(712,302),(618,)+D(716,328),(606,)+D(690,362),(602,)+D(640,393),(608,)+D(590,406),(634,)+D(540,408)]
gh=oval(g,19,14,xd=(1,0,0)); gh=one(gh); add('door_grab_handle','Door grab handle',A,gh,'#1d1e20','leather','approximate',PH,side='left')
sw=Location((634,)+D(684,300),(0,0,0))*Box(12,34,26); sw=fil(sw,sw.edges(),4); add('mirror_switch','Mirror adjuster in the grab handle',A,one(sw-gh),'#141517','ABS','approximate',PH+'. Driver\'s side only on the car',side='one')
tg=prx(T([(146,366),(186,366),(186,386),(146,386)]),669.5,672); add('door_airbag_tag','Door airbag tag',A,fil(tg,tg.edges().filter_by(Axis.X),3),'#1c1d1f','ABS','approximate',PH,side='left')
y,z=D(170,160); add('door_lock_button','Door lock button',A,Pos(660,y,z-14)*(Cylinder(4.5,26)),'#151617','ABS','approximate',PH,side='left')

# double seam line under the upper roll, as in the owner's photos of the driver's door
from stitch import cord
sm_=[]
for d_ in(5.5,11):
    q=[D(px,py+d_) for px,py in((60,234),(400,254),(720,272),(860,286),(978,292))]; q=np.array([(np.interp(t,[0,4],[671.6,671.6]),)+tuple(np.array([np.interp(t,range(5),[a[k] for a in q]) for k in(0,1)])) for t in np.linspace(.1,3.9,30)]); sm_.append(cord(q,np.tile([-1.,0,0],(30,1)),1.7,lift=0))
add('door_panel_seam','Door panel seam lines under the upper roll',A,[one(c-u-main) for c in sm_],'#1a1b1c','rubber','detailed','seen in the owner\'s photo of the lid test fit; line spacing read from it',side='left')
