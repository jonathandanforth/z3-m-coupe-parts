from pick import *
from p7 import on
k=1.502
print('groove mid h',[(round(a),round(b)) for a,b in on('h',[(u*k,v*k) for u,v in((300,110),(370,155),(440,190),(520,215),(600,225),(680,205),(760,165),(840,110),(930,45))],0)])
print('step upper h',[(round(a),round(b)) for a,b in on('h',[(u*k,v*k) for u,v in((400,125),(470,160),(540,170),(620,155),(700,100),(740,60),(760,10))],0)])
print('b bead',[plane('b',proj('b',[[768,y,zz]]),[1,0,.054],[691,0,400])[0].tolist()[1:] for y,zz in((1500,349),(1640,347),(1700,366),(1740,395),(1770,425),(1790,447))])
print('r top groove',[(round(a),round(b)) for a,b in on('r',[(1500,20),(1300,40),(1000,30),(1800,20)],0)])
print('h2',hit('l',disp('l',[(97,870)])).tolist(),'h3',hit('r',disp('r',[(1104,722),(1112,712)])).tolist())
