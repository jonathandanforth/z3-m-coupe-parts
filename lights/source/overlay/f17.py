from ov import *
im=Image.open('ph/b17.jpg').crop((0,0,1210,806)); P={'badge':(cen('hood_badge_blank'),(613,357))}
for n,a in (('kidney_right',((462,None),(608,None),(None,374),(None,483))),('kidney_left',((766,None),(620,None),(None,371),(None,482)))): pass
kr=mesh(CAR+'kidney_right.stl')[0]; kl=mesh(CAR+'kidney_left.stl')[0]
c=lambda v:(v.min(0)+v.max(0))/2
P['kidR']=(c(kr),(535,429)); P['kidL']=(c(kl),(693,427)); ws=mesh(CAR+'windshield.stl')[0]
f=lambda v,d:v[(v@np.array(d,float)).argmax()]
P['wsTL']=(f(ws,(-1,0,2)),(335,88)); P['wsTR']=(f(ws,(1,0,2)),(889,80)); P['wsBL']=(f(ws,(-2,0,-1)),(238,255)); P['wsBR']=(f(ws,(2,0,-1)),(1001,258))
hd=mesh(CAR+'hood.stl')[0]; P['hoodL']=(f(hd,(-1,-.6,-.5)),(88,402)); P['hoodR']=(f(hd,(1,-.6,-.5)),(1143,391))
tr=mesh(CAR+'front_bumper.stl')[0]
for k in P: print(k,P[k][0].round())
p=fit(P,(0,-6500,900),(0,0,700),5000,(605,403),loose=(3000,5))
B=body(['front_grille_mesh'])+lamps('headlight',only=['headlight_cover'])
np.save('c17a.npy',p); overlay(p,im,B,'out/17a.jpg')
p=refine(p,im,B,['hood','front_bumper','kidney','windshield','roof'],r=14,f0=p[6],pp=(605,403),loose=(2000,5)); np.save('c17.npy',p); overlay(p,im,B,'out/17b.jpg')
