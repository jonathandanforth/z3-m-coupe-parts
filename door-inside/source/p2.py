from pick import *
np.set_printoptions(suppress=True)
S=lambda k,p:proj(k,p).tolist()
for k in 'bc':
    print(k,'px/mm at hinge',S(k,[[755,846,423],[755,846,433]]), 'crop coords:')
    # crop -> full: x=1860+u/1.8 , y=300+v/1.8
    C=lambda u,v:(1860+u/1.8,300+v/1.8)
    P=dict(b=dict(colT=(135,1093),colB=(135,1275),armT=(95,1155),armB=(90,1240),step=(80,1165),uT=(178,390),uB=(178,590),uarmT=(140,455),uarmB=(140,560),strapT=(260,628),strapB=(260,663),bootT=(100,905),bootB=(100,1050),conB=(150,925)),
           c=dict(colT=(508,1062),colB=(505,1235),armT=(465,1125),armB=(450,1210),step=(447,1140),uT=(580,360),uB=(575,555),uarmT=(545,420),uarmB=(540,540),strapT=(655,605),strapB=(655,640),bootT=(480,850),bootB=(470,1005),conB=(540,895)))[k]
    for n,(u,v) in P.items():
        if k=='c': u-=338
        q=plane(k,[C(u,v)],[0,1,0],[0,842,0])[0]; w=plane(k,[C(u,v)],[1,0,0],[755,0,0])[0]; print(' ',n,'on Y842',q.tolist(),'on X755',w.tolist())
