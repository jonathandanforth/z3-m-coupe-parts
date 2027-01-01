"""Shares identical points, directions and surfaces inside a STEP file (each face cut from one smooth surface had written its own copy). Geometry stays the same. python sharestep.py IN OUT"""
import re,sys
def share(t):
    i=t.index('DATA;')+5; j=t.index('ENDSEC;',i); H,D,E=t[:i],t[i:j],t[j:]
    ent=[(int(m[1]),m[2],re.sub(r'\s*\n\s*','',m[3])) for m in re.finditer(r"#(\d+) ?= ?([A-Z_0-9]*)((?:[^;']|'(?:[^']|'')*')*);",D)]
    ref=re.compile(r"'(?:[^']|'')*'|#(\d+)"); M={}
    for T in({'CARTESIAN_POINT','DIRECTION'},{'B_SPLINE_SURFACE_WITH_KNOTS','B_SPLINE_CURVE_WITH_KNOTS'}):
        S={}; out=[]
        for n,k,b in ent:
            if T=={'B_SPLINE_SURFACE_WITH_KNOTS','B_SPLINE_CURVE_WITH_KNOTS'} or k not in T: b=ref.sub(lambda m:m[0] if m[1] is None else f'#{M.get(int(m[1]),int(m[1]))}',b)
            if k in T:
                q=(k,b)
                if q in S: M[n]=S[q]; continue
                S[q]=n
            out.append((n,k,b))
        ent=out
    ent=[(n,k,ref.sub(lambda m:m[0] if m[1] is None else f'#{M.get(int(m[1]),int(m[1]))}',b)) for n,k,b in ent]
    return H+'\n'+'\n'.join(f'#{n} = {k}{b};' for n,k,b in ent)+'\n'+E
if __name__=='__main__':
    a,b=sys.argv[1:3]; t=open(a).read(); s=share(t); open(b,'w').write(s); print(len(t),'->',len(s))
