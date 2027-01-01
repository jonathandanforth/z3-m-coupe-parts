exec(open('pad61.py').read())
b=T('dash_body').vertices; c=T('passenger_cover').vertices
for y in range(780,1110,15):
    f=lambda v:v[(abs(v[:,1]-y)<6)&(v[:,2]>S(v[:,:2])-5)&(v[:,2]>780)]
    B_=f(b); C_=f(c); print(y,'body right edge',B_[:,0].min().round() if len(B_) else None,'cover left edge',C_[:,0].max().round() if len(C_) else None,'crest',crx(y).round())
o=T('window_outlet_right').vertices; print(o.min(0).round(),o.max(0).round())
print('photo pts vs S1');
