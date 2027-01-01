"""Share repeated points and surfaces in a STEP file. Geometry is untouched, the file gets several times smaller."""
import re,sys,os
def slim(p):
    t=open(p).read(); a=t.index('DATA;')+5; b=t.rindex('ENDSEC;'); head,body,tail=t[:a],t[a:b],t[b:]
    ent={}
    for r in body.split(';\n'):
        r=r.replace('\n','').strip()
        if r: i,q=r.split('=',1); ent[int(i.strip()[1:])]=q.strip()
    ref=re.compile(r'#(\d+)'); mp={}
    KIND=('CARTESIAN_POINT','DIRECTION','B_SPLINE_SURFACE_WITH_KNOTS','B_SPLINE_CURVE_WITH_KNOTS','VECTOR','(BOUNDED_SURFACE')
    for k in KIND:
        seen={}
        for i,q in ent.items():
            if q.startswith(k) or q.startswith('( '+k[1:]) :
                if k not in('CARTESIAN_POINT','DIRECTION'): q=ent[i]=ref.sub(lambda m:'#%d'%mp.get(int(m[1]),int(m[1])),q)
                q2=re.sub(r"\s+",'',q); j=seen.setdefault(q2,i)
                if j!=i: mp[i]=j
    out=[head,'\n']
    for i,q in ent.items():
        if i in mp: continue
        out.append(f"#{i}={ref.sub(lambda m:'#%d'%mp.get(int(m[1]),int(m[1])),q)};\n")
    s0=os.path.getsize(p); open(p,'w').write(''.join(out)+tail); print(os.path.basename(p),round(s0/1e6,1),'->',round(os.path.getsize(p)/1e6,1),'MB')
if __name__=='__main__': [slim(p) for p in sys.argv[1:]]
