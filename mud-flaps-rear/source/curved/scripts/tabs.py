import json
tools=["Jack and two axle stands","Wheel chocks","Steel ruler","Marker","Small flashlight","Trim removal tool","Socket set","Drill with a 3 mm bit","Phillips screwdriver","Wheel nut wrench and torque wrench"]
def T(front):
    end,ax=('front','rear') if front else ('rear','front')
    flap=["flap_front.part"] if front else ["flap_lower.part","flap_arm.part"]
    buy=[{"name":"{material} filament, black","parts":flap,"note":"About {parts.mass as mass} for the pair. Bambu sells this grade as TPU for AMS.","inputs":["material = TPU 68D"]}]
    buy.append({"name":"Painter's tape"})
    if not front: buy.append({"name":"Flexible glue for TPU"})
    before=[{"title":f"Raise the {end} and take the wheels off","note":f"Park level and chock the {ax} wheels.\nSet the car on axle stands. Never work under it on the jack alone."}]
    if front: before.append({"title":"Take the old flap off and use it as the pattern","note":"Your car already has flaps here. Lay the old one on the drawing or on this model's print.\nIf the screw holes or the clips sit elsewhere, the model needs changing before you print in TPU."})
    else: before.append({"title":"Find the arch cover and its screws","note":"BMW's manual shows a plastic cover here that comes out with the wheel off.\nTwo of its screws sit at the bumper's lower corner. See if their heads hold the flap away.\nIf your car has no cover, stop here. The screws need plastic to hold in."})
    before.append({"title":"Try a cheap test print first","note":"Print one flap in any cheap filament and hold it up by hand.\nThe rolled edge should run just outside the paint, and nothing should press on it.\n"+("Turn the steering fully both ways and look at the gap." if front else "Check the arm at its top. The tire is closest there, about 19 mm away in the model.")})
    making=[{"parts":flap,"inputs":["method = print"],"steps":[{"title":"Dry the filament, then print one side","note":"Dry it 8 hours at 70 °C.\nPrint with supports and a wide brim, 5 walls, solid.\nFit the first side on the car before you print the other.","do":{"tool":"printer_3d"}}]}]
    if front: making.append({"parts":["clip_pad.part"],"inputs":["method = print"],"steps":[{"title":"Print the four clip pads","note":"Outer face down, no supports.","do":{"tool":"printer_3d"}}]})
    d='from'; Y=[0,-1,0]
    st=[{"title":"Start with the bare wheel arch","show":["car_body","car_wall"],"moves":[{"add":["car_wall"]+([] if front else ["car_lamps","car_tips"]),"on":"car_body","from":"-y"}]}]
    if front:
        for s in('left','right'):
            pass
        st.append({"title":"Hold the flaps up and mark the holes","note":"The ribs face the wheel. The rolled edge goes outside the paint.\nIt shouldn't press on the paint. Trim it if it does.","moves":[{"add":["left_flap","right_flap"],"on":"car_wall","from":"-y"}]})
        st.append({"title":"Fit the clips","note":"Slide each spring into its pad, then hook the pair through the window.\nReuse the metal clips from your old flaps if they fit.","moves":[{"add":[f"{s}_spring_{k}",f"{s}_pad_{k}"],"on":f"{s}_flap","from":"-y"} for s in('left','right') for k in('low','high')]})
        st.append({"title":"Drill the plastic and screw the flaps on","note":"Drill 3 mm holes only where there is plastic behind, away from painted metal and wiring.\nOne washer under each head. Stop before the plastic strips.","moves":[{"add":[f"{s}_screw_web",f"{s}_screw_arm"],"on":f"{s}_flap","from":"-y","by":"screw","with":"screwdriver"} for s in('left','right')]})
    else:
        st.append({"title":"Hold the lower pieces up and mark the holes","note":"The ribs face the wheel. The rolled edge goes outside the bumper edge.\nIt shouldn't press on the paint. Trim it if it does.","moves":[{"add":["left_flap","right_flap"],"on":"car_wall","from":"-y"}]})
        st.append({"title":"Glue the arms on","note":"The arm laps over the wheel side of the lower piece by 19 mm.\nGlue it, tape it, and let it cure as the glue's label says.","moves":[{"add":[f"{s}_arm"],"on":f"{s}_flap","from":"-y"} for s in('left','right')]})
        st.append({"title":"Take the cover out and drill it","note":"Mark all five holes, then undo the cover's screws and nuts and lever it out.\nDrill the 3 mm holes on a bench, away from the bumper bracket and painted metal.\nPut the cover back before you fit the flap."})
        st.append({"title":"Screw the flaps on","note":"One washer under each head.\nTighten by hand until snug. Stop before the plastic strips or the flap squashes.","moves":[{"add":[f"{s}_screw_{k}" for k in ks],"on":f"{s}_{b}","from":"-y","by":"screw","with":"screwdriver"} for s in('left','right') for b,ks in(('flap',('in','mid','out')),('arm',('arm','top')))]})
    st.append({"title":"Refit the wheels and check the gap","note":"Torque the wheel bolts to the figure in your owner's manual.\n"+("With the car on the ground, turn the steering fully both ways. Look for at least 20 mm between the tire and the flap." if front else "With the car on the ground, look at the gap all the way up the arm. Push the car down hard and look again.\nUnder 15 mm, or any touch, take the arm off or trim it."),"moves":[{"add":["car_rims","car_tires"],"on":"car_body","from":"-z"}]})
    st.append({"title":"Drive slowly, then look again","note":"After a short, slow drive, check for rub marks and loose screws.\nTake the flaps off every season and rinse behind them. An owner of an original rear pair found rust there."})
    fl=["car_body","left_flap","right_flap","car_wall","car_rims","car_tires"]+([] if front else ["left_arm","right_arm","car_lamps","car_tips"])+([f"{s}_{t}_{k}" for s in('left','right') for t in('spring','pad') for k in('low','high')] if front else [])
    return {"title":"Build it","about":"Trial fit, print and mount the flaps","show":"build","format":"4.159","buy":buy,"tools":tools,"before":before,"making":making,"steps":st,"flexible":fl}
json.dump(T(0),open('/tmp/w/r3/proj/build_it.tab.txt','w'),indent=1,ensure_ascii=False); json.dump(T(1),open('/tmp/w/f/proj/build_it.tab.txt','w'),indent=1,ensure_ascii=False)
