from pick import *
import shell as SH
F=SH.field(); fi=lambda y,z:round(float(F[int((y-806)/SH.G),int((z-290)/SH.G)]),1)
for n,y,z,x in(('tab1',1344,441,703),('tab0',1505,444,700),('tab2',1212,424,710),('six',1297,607,687),('b',1167,523,715),('h9',1496,602,698),('low0',1327,403,693)): print(n,'model steel',fi(y,z),'photo',x)
for X in(685,691,697):
    for n,p in dict(topedge=(800,2),slotL=(672,100),slotR=(823,97),slotT=(745,88),slotB=(745,112),sq=(908,58),sq2=(728,62),dark=(662,25),darkb=(662,45),darkL=(640,20),darkR=(686,20)).items(): print(X,n,plane('l',disp('l',[p]),[1,0,.054],[X,0,620])[0].tolist(),end=' ')
    print()
