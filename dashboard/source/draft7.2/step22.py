import os,sys; from OCP.STEPControl import *; from OCP.gp import gp_Trsf,gp_Vec; from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform; from OCP.Interface import Interface_Static; import csv
R={os.path.basename(r['stl'])[:-4]:os.path.basename(r['step']) for r in csv.DictReader(open('dashboard/parts.csv'))}
W=open('work/changed9.txt').read().split(); F={'heater_housing','heater_pipes','evaporator_pipes','heater_cable_defroster','heater_cable_footwell','heater_cable_temperature','center_duct','side_duct_left','condensation_hoses'}
os.makedirs('st9',exist_ok=True); t=gp_Trsf(); t.SetTranslation(gp_Vec(0,-14,20))
for n in W:
    if n in F: print('FACET',n,R[n]); continue
    r=STEPControl_Reader(); r.ReadFile('dashboard/step/'+R[n]); r.TransferRoots(); s=BRepBuilderAPI_Transform(r.OneShape(),t,True).Shape(); w=STEPControl_Writer(); Interface_Static.SetIVal_s('write.surfacecurve.mode',0); w.Transfer(s,STEPControl_AsIs); w.Write('st9/'+R[n])
