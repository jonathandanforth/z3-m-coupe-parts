"""plastic front cover of the engine: its lower lip stands up to 9 mm further forward in the scan than drawn (the top fits within 1.5 mm); bent forward from the crest down. Its bolts go along."""
import trimesh,numpy as np,os
D='project/w/d3/stl/';OUT='work/n51/'
def w(v,A=6.):
    y=v[:,1];s=np.clip((-236-y)/40,0,1);s=s*s*(3-2*s)*.6+s*.4;x=np.clip((-200-v[:,0])/55,0,1);return -A*s*(1-.35*x)
def bend(m):
    v=np.array(m.vertices);v[:,1]+=w(v);return trimesh.Trimesh(v,m.faces,process=False)
if __name__=='__main__':
    m=trimesh.load(D+'timing-cover.stl');t=bend(m);print(t.is_watertight,len(t.faces),m.bounds.round(1).tolist(),t.bounds.round(1).tolist())
    b=trimesh.load(D+'timing-cover-bolts.stl');L=b.split(only_watertight=False);o=[]
    for q in L:
        c=q.bounds.mean(0);k=w(np.array([[c[0],q.bounds[0,1]+4,c[2]]]))[0];q=q.copy();q.apply_translation((0,k,0));o.append(q);print(c.round(),round(float(k),1))
    b=trimesh.util.concatenate(o)
    for d in('','fine/'):t.export(OUT+d+'timing-cover.stl');b.export(OUT+d+'timing-cover-bolts.stl')
