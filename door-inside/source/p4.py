from pick import *
for Z in(640,648,655,661): print('upper barrel low end at Z',Z,plane('h',[(2080,75)],[0,0,1],[0,0,Z]).tolist())
for Z in(405,409,413): print('lower barrel low end at Z',Z,plane('h',disp('h',[(1338,712)]),[0,0,1],[0,0,Z]).tolist())
import shell as SH
for y,zz in((875,423),(882,673),(860,423),(862,673),(890,423)):
    i=int((y-806)/2);j=int((zz-290)/2);print('skin',y,zz,SH.Xs[i,j])
f=SH.field()
for zz in(300,304,308,312,316,320,330,350,380,423): print(zz,'Y1000',round(f[int((1000-806)/2),int((zz-290)/2)],1),'Y940',round(f[67,int((zz-290)/2)],1),'skin',round(SH.Xs[97,int((zz-290)/2)],1))
