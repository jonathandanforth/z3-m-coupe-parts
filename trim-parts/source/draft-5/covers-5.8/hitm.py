exec(open('hitd.py').read().split("for p in L")[0])
for p in sys.argv[1:]:
    for dz in(-25,0):
        M=np.eye(4); M[2,3]=dz; a,t=mf(p,M)
        if a.status()!=m3.Error.NoError: print(p.split('/')[-1],a.status(),t.is_watertight,t.bounds.round(0).tolist()); break
        for k in cov:
            x=cov[k]^a; b=np.array(x.bounding_box()).round(0) if x.volume()>.5 else ''
            print(p.split('/')[-1],dz,k,'5.7:',vol(cur[k],a),'5.8:',vol(cov[k],a),b,'gap',round(cur[k].min_gap(a,40),1),round(cov[k].min_gap(a,40),1))
