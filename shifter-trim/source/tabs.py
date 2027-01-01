import json
R='private/project/'
I=json.load(open('work/w/sinfo.json'))
let={}
def ramp(n,a,b): let[n+'_c']=f"min(max((go - {a}) / {b-a:g}, 0), 1)"; let[n]=f"{n}_c * {n}_c * (3 - 2 * {n}_c)"
# out: knob, lever, switches, strip screws, strips, trim screws, trim; then back
for n,a,b in(('k',0,.9),('v',1,1.9),('sw',2,2.9),('ss',3,3.9),('st',4,4.9),('ts',5,5.9),('t',6,7),
 ('t2',7.2,8),('ts2',8,8.4),('st2',8.5,9.2),('ss2',9.2,9.9),('sw2',10,10.9)): ramp(n,a,b)
let['strips']='st - st2';let['sscrew']='ss - ss2';let['tscrew']='ts - ts2';let['tr']='t - t2';let['swi']='sw - sw2'
let['step']="if(go < 1, 1, if(go < 2, 2, if(go < 3, 3, if(go < 4, 4, if(go < 5, 5, if(go < 6, 6, if(go < 7.1, 7, if(go < 8.5, 8, if(go < 10, 9, 10)))))))))"
mv=[{"parts":["m.knob","m.boot","m.ring","m.gasket"],"by":[0,0,"270 mm * k"]},
 {"parts":["m.lever"],"by":[0,0,"-230 mm * v"]},
 {"parts":["m.switch_right","m.switch_left"],"by":[0,0,"200 mm * swi"]},
 {"parts":["m.buttons"],"by":["-6 mm * swi","-110 mm * swi","155 mm * swi"]},
 {"parts":["m.trim"],"turn":"25 deg * min(tr * 2, 1)","axis":"+x","about":[0,0,0],"by":[0,"2.5 mm * min(max(tr * 4 - 1, 0), 1)","110 mm * max(tr * 2 - 1, 0)"]},
 {"parts":["strip_driver"],"by":["-85 mm * strips",0,"-10 mm * strips"]},{"parts":["strip_passenger"],"by":["85 mm * strips",0,"-10 mm * strips"]}]
for n,(p,d) in I.items():
    v='sscrew' if n.startswith('strip') else 'tscrew'
    mv.append({"parts":[n],"by":[f"{-60*x:.1f} mm * {v}" if abs(x)>1e-6 else 0 for x in d]})
low=[-.8,-.9,-.75]; hi=[.75,-1,.8]
ssc=[n for n in I if n.startswith('strip')]; tsc=[n for n in I if n.startswith('trim')]
rows=[{"name":"Step","slider":"go","range":[0,11],"start":0,"shownAs":"ratio"},
{"name":"1 Knob and boot","parts":["m.knob","m.boot"],"color":"orange","look":hi,"note":"Battery off first, since airbag wiring is near. Pull the knob straight up, don't twist it: it lets go suddenly, so keep your face back. Then lift out the boot and the foam under it."},
{"name":"2 Console screws","parts":["console"],"color":"gray","look":hi,"note":"The leather strips are screwed on from inside, so the console must come out. Take out the radio, the parking brake boot and the panel under it. Undo the rear screw on each side, two per side at the front under small caps, and those behind the radio."},
{"name":"Lift it out","parts":["console"],"color":"gray","look":hi,"note":"Unclip the heater controls and push them inward. Lift the console's rear a little, pull it back until its front guides let go, unplug the lighter and switches, then guide it over the parking brake lever."},
{"name":"3 Lighter and switches","parts":["m.switch_right","m.switch_left","m.buttons"],"color":"orange","look":hi,"note":"Push the window switches, buttons and lighter out from behind. Old trims crack at the switch holes, so press the switch's clips in instead of forcing it. Edges in there can be sharp."},
{"name":"4 Strip screws","parts":ssc,"color":"red","look":low,"note":"Lay the console upside down on a clean blanket so the leather can't scuff. Each padded leather strip has three screws on the inside: beside the radio panel, beside the lighter and near the window switch. Keep them apart from the trim's screws."},
{"name":"5 Leather strips off","parts":["strip_driver","strip_passenger"],"color":"blue","look":low,"note":"With all three screws out, the strip should come away sideways. Never pry it from the outside or pull on the seam. If it sticks, look for a screw you missed. Do both sides: they cover the trim's edges."},
{"name":"6 Trim screws","parts":tsc,"color":"red","look":low,"note":"First unscrew the steel bracket beside each switch hole and move it aside. Then undo the four screws that hold the trim from below: one just in front of each switch hole and two behind the sloped part."},
{"name":"7 Old trim out","parts":["m.trim"],"color":"orange","look":hi,"note":"Tip the front edge up first, about 25 degrees. Then ease the trim 2 to 3 mm toward the front, so its three rear tongues leave their pockets, and lift. Don't pry up the rear edge: that snaps the tongues."},
{"name":"8 New trim in","parts":["m.trim"],"color":"green","look":hi,"note":"Hold it tipped, tongues in their pockets, then lower the front. Each switch pocket drops between the console's ledge and rear wall with 1 to 2 mm to spare, so don't force it. Start all four screws by hand and only snug them: they cut into plastic. Steel brackets go back last."},
{"name":"9 Strips back on","parts":["strip_driver","strip_passenger"],"color":"blue","look":low,"note":"The strip's inner edge goes over the trim's side rail. Start all three screws before you tighten any."},
{"name":"10 Switches in","parts":["m.switch_right","m.switch_left"],"color":"green","look":hi,"note":"Plug each switch in below, then push it down until it clicks. Try every gear and all the switches before the console goes back in."}]
T={"title":"Take it out","about":"How to get the old trim out without hurting the leather, and the new one in","show":"model","format":"4.163",
"headline":"Step {step:0} of 10","note":"Drag the slider, or click a step to read it. The order follows the maker's repair steps for this console. The drawn supports and screw places are approximate.",
"look":hi,"hide":["m_solid","plain","plain_solid"],"let":let,"moves":mv,"rows":rows}
json.dump(T,open(R+'take_it_out.tab.txt','w'),indent=1)
