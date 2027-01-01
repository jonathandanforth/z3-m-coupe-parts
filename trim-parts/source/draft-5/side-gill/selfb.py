import sys,cadquery as cq
from OCP.BOPAlgo import BOPAlgo_ArgumentAnalyzer
def faulty(s):
    a=BOPAlgo_ArgumentAnalyzer(); a.SetShape1(s.wrapped); a.ArgumentTypeMode=True; a.SelfInterMode=True; a.Perform(); o=[]
    for r in a.GetCheckResult():
        for q in list(r.GetFaultyShapes1())[:2]: o.append((str(q.ShapeType()).split('_')[-1],[round(t,1) for t in cq.Shape.cast(q).Center().toTuple()]))
    return o
if __name__=='__main__':
    for n in sys.argv[1:]: f=faulty(cq.Shape.importBrep(n)); print(n,len(f),f[:12],flush=True)
