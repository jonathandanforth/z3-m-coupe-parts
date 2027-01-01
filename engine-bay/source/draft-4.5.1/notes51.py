"""4.5.1: open mismatches between photos and model"""
PH='two matched photos of like cars, from the front and from above, checked against the scan of this car'
C='stock-airbox-back-half stock-airbox-clip-1 stock-airbox-clip-2 stock-airbox-outlet-trumpet stock-airbox-resonator stock-airbox-sensor-socket washer-hose-main washer-hose-rear washer-hose-guard control-box-seal fender-side-wall-right front-panel-lower timing-cover timing-cover-bolts vacuum-pipe'.split()
def apply(o):
    for n in C:o[n]['draft']='4.5.1'
    T={'stock-airbox-back-half':'Horn, crease and the arm\'s seat lie within 3 to 5 mm on two photos taken from different sides.',
     'stock-airbox-resonator':'Hollow arm with a closed end, as in both photos. Its front wall leans back.',
     'stock-airbox-sensor-socket':'Collar with two double rings and the two catches for the wire clips. Takes the mouth of the air meter.',
     'stock-airbox-outlet-trumpet':'Hidden inside the horn. Shape from the scan of the loose airbox, drawn narrower to fit.',
     'washer-hose-main':'Lies on the wiring along the outer fender, crosses it and runs outside the control unit box to the hood hinge, as in the photo from above. The first part behind the tank is hidden and guessed.',
     'washer-hose-rear':'Second outlet of the double pump. Lies beside the other hose and dives behind the strut tower, as in the photo. It goes on through the body there, so it is cut short.',
     'control-box-seal':'Round bead on top, ribbed skirt down the outside, as in the photo. Joint at the front.',
     'fender-side-wall-right':o['fender-side-wall-right']['note'].rstrip()+' An upright edge carries the seal of the control unit box.',
     'timing-cover':'Ledge, windows and bolts agree with the photo within about 3 mm. The lower lip is a compromise: the scan of this car has it about 3 mm further forward, the photo about 6 mm further back.',
     'timing-cover-bolts':o['timing-cover-bolts']['note'],
     'front-panel-lower':'Three windows and round end plates as in BMW\'s drawing. Its lower edge sits on the undertray. Not in any photo yet.',
     'vacuum-pipe':'Shows in the photo between the front cover and the radiator hose. It crosses the front of the engine there. The way round the right corner of the head is hidden and guessed.'}
    for n,t in T.items():o[n]['note']=t
    for n in 'stock-airbox-back-half stock-airbox-clip-1 stock-airbox-clip-2 stock-airbox-resonator stock-airbox-sensor-socket control-box-seal washer-hose-main washer-hose-rear vacuum-pipe'.split():o[n]['source']=PH
