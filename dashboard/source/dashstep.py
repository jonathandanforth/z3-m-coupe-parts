"""The dash's own parts in one STEP file, from the single files."""
import json,os,csv
C={r['name']:r['step'] for r in csv.DictReader(open('dashboard/parts.csv'))}
FN=lambda n:'dashboard/'+C.get('dash_'+n,C.get(n,'step/dash_'+n+'.step'))
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs,STEPControl_Reader
from OCP.Interface import Interface_Static
w=STEPControl_Writer(); Interface_Static.SetIVal_s('write.surfacecurve.mode',0); k=0
for n in json.load(open('fin/parts.json')):
    r=STEPControl_Reader(); assert int(r.ReadFile(FN(n)))==1,n; r.TransferRoots(); w.Transfer(r.OneShape(),STEPControl_AsIs); k+=1
print(k,w.Write('z3-dashboard.step'))
