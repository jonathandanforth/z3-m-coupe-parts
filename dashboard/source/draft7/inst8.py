import csv,shutil,os
D='dashboard/'; R=list(csv.DictReader(open(D+'parts.csv'))); K=list(R[0]); CH=set(open('work/changed8.txt').read().split()); FC={'driver_cover','passenger_cover','window_outlet_left','window_outlet_right','side_vent_seal','side_duct_left','side_duct_right','window_duct_left','window_duct_right','light_switch_symbols'}
G={'dash_body','driver_cover','passenger_cover','airbag_lid','glove_box'}; import sys; k=0
for r in R:
    n=os.path.basename(r['stl'])[:-4]; s=r['source']
    if n in CH:
        shutil.copy(f'n8/{n}.stl',D+r['stl']); k+=1; s=s.replace(' (STEP made of flat facets)','')
        if 'draft 7' not in s: s+="; redrawn in draft 7: "+("driver's end from the owner's scan of 29 December, " if n not in('passenger_cover','side_vent_right','window_outlet_right','window_duct_right','side_duct_right') else 'passenger end from two matched photos, ')+'checked on photo overlays'
        if n in FC: s+=' (STEP made of flat facets)'
        if len(sys.argv)>1: shutil.copy('st8/'+os.path.basename(r['step']),D+r['step'])
    if n in('driver_cover','passenger_cover') and 'dash-grain' not in s: s+='; surface: dash grain, ../texture-library/dash-grain'
    r['source']=s
with open(D+'parts.csv','w',newline='') as f: w=csv.DictWriter(f,K); w.writeheader(); w.writerows(R)
print('installed',k,'of',len(CH))
