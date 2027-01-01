from b18 import *
def hitc(c,px,ax,val):
    f,r,t=c;R=ovt.Ro.from_rotvec(r).as_matrix();C=-R.T@t;d=R.T@np.array([(px[0]-W/2)/f,(px[1]-H/2)/f,1]); return (C+(val-C[ax])/d[ax]*d).round(0).tolist()
if __name__=='__main__':
    x0,xL,xR=dx,535+dx,-535+dx
    # cassette edge at the gap
    a=dict(L15L=(c1,xL,[(391,144),(385,152),(380,163),(376,175),(374,188),(373,200),(373,209)]),L15R=(c1,xR,[(1534,105),(1540,117),(1546,131),(1550,146),(1552,160),(1551,171)]),
    L18L=(c2,xL,[(304,450),(297,463),(291,478),(287,492),(286,508),(286,525)]),L18R=(c2,xR,[(1507,387),(1514,400),(1521,416),(1528,434),(1532,448),(1532,460)]))
    for k,(c,x,p) in a.items(): print(k,[hitc(c,q,0,x)[1:] for q in p])
    # end cover: outer ridge  (top edge to tip), lower edge
    print('ridge plane? L15', [hitc(c1,q,1,y) for q,y in(((345,133),2150),((320,155),2180),((300,180),2215),((279,202),2255))])
    # pull edge of the rolled-in cover at plane Y
    for y in(2275,2300,2330): 
        print('lip',y,{k:hitc(c1,q,1,y) for k,q in dict(barL=(431,216),barR=(1487,186),tabL0=(431,213),tabL1=(431,222),cornL=(455,224),cornR=(1458,190),q1=(480,245),q2=(540,268),q3=(700,290),mid=(955,298),q4=(1200,280),q5=(1350,250),q6=(1430,220),gl=(886,212),gr=(1008,212),gb=(947,233),backbarL=(345,222),backbarR=(1590,186)).items()})
    # drawn cover in L018, plane z about 815
    for z in(805,815,825): print('drawn',z,{k:hitc(c2,q,2,z) for k,q in dict(fL=(250,540),fR=(1577,474),eL=(75,800),eR=(1798,715),stL=(36,965),stR=(1798,872),mid=(900,1222),g0=(848,955),g1=(1055,943),g2=(1050,1045),g3=(850,1045),s0=(863,1010),s1=(1052,1000),s2=(955,980),s3=(955,1030),ribL0=(230,890),ribL1=(230,900),e1=(300,1205),e2=(1500,1170),cl=(60,1100)).items()})
