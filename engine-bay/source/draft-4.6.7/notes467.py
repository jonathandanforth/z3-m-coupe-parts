"""4.6.7: registry entries of the redrawn firewall and everything seated on it. apply(o) changes the dict of 4.6.6 into 4.6.7 (865 parts)."""
import json
CL={'cable-holder-08':0,'cable-holder-09':0,'cable-holder-18':0,'cable-holder-28':0,'plug-holder-05':8,'plug-holder-06':8,'plug-holder-07':0,'plug-holder-08':0,'plug-holder-09':13,'plug-holder-11':0,'plug-holder-12':0,'plug-holder-13':0,'plug-holder-14':0}
CH={'firewall':'redrawn as one clean sheet, 2.4 mm. The hole for the steering column sits on the column line measured from five photos (X 305, Y 595, Z 547 master), 15 to 20 mm from the old one, on a flat seat square to the column with three screw holes. Every round hole is round again, each clip has its own hole, and the top edge stays below the cowl cover',
'control-loom':'runs 3 mm further forward at X -560 to -400, so it no longer cuts into the sheet','heater-valve-plug':'cable bent 12 mm forward, over the step of the sheet instead of through it',
'firewall-insulation':'back follows the new sheet; notch for one plug holder','cowl-seal':'groove follows the new edge','heater-pipe-seal':'fits the new sheet','cowl-pads':'fit the new sheet','cowl-panel':'edge trimmed where it ran 7 mm into the sheet',
'front-wall-center-strut':'1.2 mm forward, lies on the sheet'}
for n,z in CL.items():CH[n]='base lies on the sheet, shank in its own round hole'+(f'; moved up {z} mm, clear of the cable opening' if z and n!='plug-holder-06' else '; moved up 8 mm, clear of the heater hose' if z else '')
DROP=[]
def apply(o):
    for n in CH:o[n]['draft']=(o[n]['draft'].split(', refitted')[0]+', refitted in 4.6.7') if n!='firewall' else '4.6.7'
    f=o['firewall'];print('was:',f['source'],'|',f['note'])
    f['source']="hidden behind the engine except where the scan shows the air conditioning pipes; the rest follows the parts in front of it, the cowl and the floor, with the pressed beads of BMW body drawings R41 0607 and 0612. Steering column hole: on the column line measured from the steering wheel in five photos (interior draft 13.11)"
    f['note']='The column hole is good to about 15 mm sideways. Its seat and the three screw holes are estimated: square to the column, as the bearing needs it. The clip holes and most other openings are estimated too. Sheet 2.4 mm.'
    return o
if __name__=='__main__':
    o=apply(json.load(open('work/R466.json')));json.dump(o,open('work/R467.json','w'));print(len(o),len(CH),sum(q['level']=='detailed' for q in o.values()),sum(q['level']!='detailed' for q in o.values()),o['firewall']['level'])
