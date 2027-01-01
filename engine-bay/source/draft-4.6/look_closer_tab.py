import json,sys,subprocess,os,copy
from concurrent.futures import ThreadPoolExecutor
P='project/w/eng/project/'
case=[]  # unnamed on purpose: which of them exist depends on the engine case switch
low='crank_small_parts flywheel_front flywheel_rear crank_damper rod rod_fittings piston piston_pin piston_rings main_bearing_shells main_bearing_caps main_bearing_bolts oil_spray_nozzles oil_pump oil_pump_inside oil_pump_small oil_pump_chain oil_deflector cylinder_head_studs crank_seal_cover crank_seals crank_seal_bolts spark_plugs spark_plug_boots cylinder_head_bolts'.split()
top='bearing_ledges camshaft_bearing_caps camshaft_cap_nuts valve_guides valve_stem_seals valve_seats valve_spring_seats'.split()
valves='intake_valves intake_lifters intake_plates intake_keepers exhaust_valves exhaust_lifters exhaust_plates exhaust_keepers valve_springs_outer valve_springs_inner'.split()
base=low+top
drive=base+valves
def others(side): # everything of the valve gear but cylinder 1 on one side
    o='exhaust' if side=='intake' else 'intake'
    return [f'{side}_{k}{i}' for k in('valves','lifters','plates','keepers') for i in range(2,7)]+[f'{o}_{k}' for k in('valves','lifters','plates','keepers')]
chains='timing_chain_main timing_chain_camshafts timing_chain_rails timing_chain_tensioners crank_wheels cam_wheels_exhaust cam_wheels_intake cam_bolts_exhaust cam_bolts_intake cam_adjuster_cylinder'.split()

def sec(): return low+chains+['crankshaft','camshaft_cap_nuts']+[f'{s}_{k}{i}' for s in('intake','exhaust') for k in('valves','lifters','plates','keepers') for i in range(2,7)]
rows=[
 {"name":"Crankshaft","slider":"crank","range":[0,"720 deg"],"start":0,"step":"24 deg","shownAs":"angle","parts":["crankshaft","crank_wheels"]},
 {"name":"Main chain","value":"96 links","parts":["timing_chain_main"],"color":"blue","label":True,"zoom":True,"look":[-0.25,-1,0.1],"hide":drive+['camshaft_intake','camshaft_exhaust'],
  "note":"From 15 teeth on the crankshaft to 30 on the exhaust camshaft, so the camshafts turn at half speed. The 15 teeth are counted in a photo. The links are worked out from them."},
 {"name":"Camshaft chain","value":"56 links","parts":["timing_chain_camshafts"],"color":"orange","label":True,"zoom":True,"look":[0.25,-1,0.25],"hide":drive+['crankshaft','crank_wheels'],
  "note":"Passes the drive on from the exhaust camshaft to the intake camshaft, 30 teeth to 30. The links are worked out, not counted."},
 {"name":"Exhaust sprocket","value":"2 × 30 teeth","parts":["cam_wheels_exhaust"],"color":"purple","label":True,"zoom":True,"look":[0.55,-1,0.3],"hide":drive+['crankshaft','crank_wheels','timing_chain_camshafts'],
  "note":"Two rows of teeth: the main chain runs on the rear one, the camshaft chain on the front one."},
 {"name":"Camshaft adjuster","value":"intake only","parts":["cam_wheels_intake","cam_adjuster_cylinder"],"color":"green","label":True,"zoom":True,"look":[1,-0.75,0.35],"hide":drive+['crankshaft','crank_wheels','timing_chain_main','timing_chain_rails','timing_chain_tensioners'],
  "note":"Oil pressure slides a piston along the camshaft. Its slanted splines turn the camshaft against the chain. The inside is estimated, as no photo shows it."},
 {"name":"Exhaust valves, cyl. 1","value":"{ex_lift as length:1} open","parts":["exhaust_valves1","camshaft_exhaust"],"color":"red","zoom":True,"look":"front","section":{"axis":"y","position":"-169.6 mm"},"hide":sec(),"faint":[],
  "note":"Cut through cylinder 1: lobe, lifter, two springs, valve. Nearly full open at 264° on the slider. The lobe's shape is estimated, since BMW publishes no cam timing."},
 {"name":"Intake valves, cyl. 1","value":"{in_lift as length:1} open","parts":["intake_valves1","camshaft_intake"],"color":"yellow","zoom":True,"look":"front","section":{"axis":"y","position":"-169.6 mm"},"hide":sec(),"faint":[],
  "note":"The same cut on the intake side. Nearly full open at 456° on the slider."},
 {"name":"Rails and tensioners","value":"estimated","parts":["timing_chain_rails","timing_chain_tensioners"],"zoom":True,"look":[-0.5,-1,0.15],"hide":drive+['camshaft_intake','camshaft_exhaust','timing_chain_camshafts'],
  "note":"The guide is on the pulling side. Opposite it, an oil-fed piston presses the tensioner rail against the slack side. A second tensioner lifts the camshaft chain."},
 {"name":"Camshaft bearings","value":"2 × 7","parts":["bearing_ledges","camshaft_bearing_caps"],"zoom":True,"look":[0.8,-0.6,0.9],"hide":[x for x in base if x not in('bearing_ledges','camshaft_bearing_caps','camshaft_cap_nuts')]+valves+['crankshaft','crank_wheels','timing_chain_main','timing_chain_rails','timing_chain_tensioners'],
  "note":"Each camshaft runs in a separate aluminum ledge that also holds the lifters. The ledges lean outward by 19°, measured in a photo of a bare cylinder head."},
 {"name":"Valve springs","value":"2 per valve","parts":["valve_springs_outer","valve_springs_inner","intake_valves","intake_lifters","intake_plates","intake_keepers","exhaust_valves","exhaust_lifters","exhaust_plates","exhaust_keepers"],"zoom":True,"look":[1,-0.55,0.3],"hide":base+['crankshaft','crank_wheels','timing_chain_main','timing_chain_rails','timing_chain_tensioners'],
  "note":"An outer and an inner spring close each of the 24 valves. They are drawn closed and don't shorten when the engine turns. Sizes are estimated."},
]
tab={"title":"Look closer","about":"Zoom in on camshafts and timing chains","show":"model","format":"4.163",
 "headline":"Crank {crank as angle:0}, cams {crank / 2 as angle:0}",
 "note":"Click a row to zoom in. One step of the slider is one chain link, so the chains are drawn standing still.",
 "look":[0.62,-1,0.38],"hide":base,"faint":["rest"],
 "let":{"ex_a":"abs(crank - 255 deg) / 2","in_a":"abs(crank - 465 deg) / 2",
  **{f"{k}_lift":f"if({k}_a < 45 deg, 10.2 mm * (1 - ({k}_a / 45 deg) * ({k}_a / 72 deg)), if({k}_a < 72 deg, 10.2 mm * ((72 deg - {k}_a) / 72 deg) * ((72 deg - {k}_a) / 27 deg), 0 mm))" for k in("ex","in")}},
 "rows":rows}
if __name__=='__main__':
    json.dump(tab,open(P+'look_closer.tab.txt','w'),indent=1,ensure_ascii=False)
