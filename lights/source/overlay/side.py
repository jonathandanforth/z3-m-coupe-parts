from ov import *
def b(n): return mesh(CAR+n+'.stl')[0]
for n in ('gill_chrome_right','gill_badge_plate_right','side_panel_right','side_repeater_right','f_repeater_base_right','gill_right','f_side_marker_left'):
    f=CAR+n+'.stl'
    if os.path.exists(f): v=b(n); print(n,v.min(0).round(1),v.max(0).round(1))
c=b('gill_chrome_right'); s=b('side_panel_right'); g=b('gill_badge_plate_right')
e=lambda v,w:v[(v@np.array(w,float)).argmax()]
P={'chF':(e(c,[0,-1,0]),(1022,379)),'chR':(e(c,[0,1,0]),(70,382)),
'sRT':(e(s,[-.3,1,1]),(33,250)),'sRB':(e(s,[-.3,1,-1]),(48,472)),'sFB':(e(s,[-.2,-.35,-1]),(1018,468)),'sFT':(e(s,[-.2,-1,.8]),(1140,264)),
'bRB':(e(g,[-.2,1,-1]),(73,351)),'bRT':(e(g,[-.2,.6,1]),(99,307)),'bFT':(e(g,[-.2,-1,1]),(195,308)),'bFB':(e(g,[-.2,-1,-1]),(192,353))}
for k,v in P.items(): print(k,v[0].round(1))
p=fit(P,(-3500,500,900),(-800,550,620),4500,(605,403),loose=(2500,8)); np.save('c55.npy',p)
print('---')
G=b('gill_right'); P={'chF':(e(c,[0,-1,0]),(1022,379)),'chR':(e(c,[0,1,0]),(70,382)),'gRT':(e(G,[-.1,1,1]),(34,251)),'gRB':(e(G,[-.1,1,-1]),(48,472)),'gFB':(e(G,[-.1,-.5,-1]),(1020,468)),'gFT':(e(G,[-.1,-1,.6]),(1154,285)),
'bRB':(e(g,[-.2,1,-1]),(73,351)),'bRT':(e(g,[-.2,.6,1]),(99,307)),'bFT':(e(g,[-.2,-1,1]),(195,308)),'bFB':(e(g,[-.2,-1,-1]),(192,353)),'sRT':(e(s,[-.3,1,1]),(50,478))}
for k,v in P.items(): print(k,v[0].round(1))
p=fit(P,(-4000,500,900),(-800,570,600),7000,(605,403),loose=(4000,8)); np.save('c55.npy',p)
def onx(p,u,v,X):   # ray to plane x=X
    R=Ro.from_rotvec(p[:3]).as_matrix(); d=np.array([(u-p[7])/p[6],(v-p[8])/p[6],1])@R; t=(X-p[3])/d[0]; return p[3:6]+d*t
for n,uv in dict(gtF=(930,547),gtFc=(918,543),gtR=(765,543),gR=(710,588),bR=(728,604),bF=(862,603),gFlow=(893,592)).items(): print(n,onx(p,*uv,-799).round(1))
