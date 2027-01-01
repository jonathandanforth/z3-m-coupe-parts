import lview,json
from lview import *
P=json.load(open('out/meta.json')); lview.P=P
def allsc(skip=()):
    s=None
    L=[n for n in P if not any(k in n for k in skip)]
    s=scene([n for n in L if not n.endswith('_right') or P[n]['side']=='one' and not n.startswith(('wheel','tyre'))]); r=scene([n for n in L if 'mirr' in P[n]['side']],True)
    for m in list(r.mesh_nodes): s.add(m.mesh)
    r2=scene([n for n in L if n.endswith('_right') and n.startswith(('wheel','tyre'))])
    for m in list(r2.mesh_nodes): s.add(m.mesh)
    return s
if __name__=='__main__':
    s=allsc(); a=shot(s,(.35,-.75,-.9),(0,1350,250),1500,(1500,1000)); b=shot(s,(.4,.8,-.9),(0,1350,250),1500,(1500,1000))
    o=Image.new('RGB',(1500,2000)); o.paste(a,(0,0)); o.paste(b,(0,1000)); o.save('hero.jpg',quality=90)
