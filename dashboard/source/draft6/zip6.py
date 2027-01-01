import csv
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs,STEPControl_Reader
from OCP.Interface import Interface_Static
D='dashboard/'; w=STEPControl_Writer(); Interface_Static.SetIVal_s('write.surfacecurve.mode',0)
for r in csv.DictReader(open(D+'parts.csv')): q=STEPControl_Reader(); q.ReadFile(D+r['step']); q.TransferRoots(); w.Transfer(q.OneShape(),STEPControl_AsIs)
w.Write('work/z3-dashboard-draft6.step')
