p='engine-bay/README.md'
s=open(p).read()
def r(a,b,c=1):
    global s
    assert s.count(a)>=1,a[:70]
    s=s.replace(a,b,c)
r('# M Coupe engine bay, draft 4.3.1\n\n814 parts','# M Coupe engine bay, draft 4.4\n\n836 parts')
r('(US S52), 2026-12-28.','(US S52), 2026-12-29.')
r('492 are modeled in detail, 322 are approximate','508 are modeled in detail, 328 are approximate')
r('## What changed in 4.3.1\n','''## What changed in 4.4

25 parts are new, 43 are redrawn or moved, 3 are gone (`draft` in `parts.csv` says 4.4). The source is three photos of like M Coupes from the internet, seen on 2026-12-29: across the front of the engine, the whole front with the hood open, and the electric fan close up. `photo-parts-2026-12-29.csv` lists every part in them, with BMW's number, the file here and what became of it (114 entries, plus 9 for hidden parts that belong to them). The photos themselves are not stored here.

The camera position of each photo was worked out from parts that the scan of this car fixes. Where the photo car and the scan differ, the scan wins.

- **Electric fan** sat about 8 cm too far back, 6 cm too low and was too small. Grille, blades, ring, motor and holders are redrawn, with BMW's intermediate ring. The bent steel tube in front of it is new in shape, with its welded strap, bracket and bolt.
- **Front panel** has its ledge, steep front wall, round recesses and holes, plus the sheet under its front edge, the two upright stays and the lower cross member. The rings of the hood locks lie flush now.
- **Three wrong names corrected.** The parts taken for hood stops are the mounts of the condenser: screw, sleeve, rubber grommet and nut. The ones taken for headlight knobs are the threaded hood stops. The six small plugs at the lock rings are the Torx bolts of the hood locks.
- **Condenser** moved 17 mm rearward onto those mounts. A pale hooked bracket on each side is new; the scan shows it too.
- **Cam adjuster** redrawn: housing with bolted pad, solenoid with its cable, bent lifting eye, oil line with hollow bolt and copper rings. The silver casting behind it was an open gap before.
- **Front cover of the engine** has its open mouth with three fins, bolt pocket and rim. The oil filter cover has its eight hollows.
- **Washer tank** redrawn and shown by default, with cap, strainer, pump, seals, level switch, foam pad, push button and corrugated guard. This car has one; it is only not in use. The outline was measured from two photos at once and lines up with both within 5 to 10 mm; it holds about 4.8 liters inside. Hidden and guessed: the underside, which follows the wheel housing, the place of pump and level switch in the lower part, and the way of the two new hoses (to the hood and to the rear window). Its STEP file is made of flat faces.
- **Loose ends.** The two fuel hoses between the intake pipes, the two conduits at the round diagnosis plug, the ribbed conduit beside the cam cover and the thick conduit from the cable duct stopped in mid-air where the scan loses them. They now lead on to where they belong; those last stretches are a guess.
- **Smaller:** worm clamp on the upper radiator hose, quick connector and bellows of the vent pipe, cover and rivet of the hood's safety catch, two air conditioning lines moved clear of the condenser.
- **New option:** the oil sticker on the front cover, in the group "stock parts missing on this car", off. The scan shows none on this car.
- **BMW numbers** added or corrected for about 60 parts. `intake-boot` had the number of the airbox suction tube.

**Only on the photo car, not copied:** front panel painted black, stock strut tops, plastic engine covers on, a wider radiator seal.

**Could not be identified:** the pale brackets beside the condenser mounts and the fan's steel tube (drawn, number not found), a thin cord at the coolant tank's vent screw, a brown collar under the cam adjuster's hollow bolt, a bright round housing behind the oil filter.

## What changed in 4.3.1
''')
r('- `stl/`, `step/`: the parts in car position','- `photo-parts-2026-12-29.csv`: every part in the three photos behind 4.4, 123 rows.\n- `stl/`, `step/`: the parts in car position')
r('- `source/`: the CadQuery scripts. `draft-4.3/`','- `source/`: the CadQuery scripts. `draft-4.4/` draws the parts of 4.4 (`p3_zt.py` the front end, `p3_zu.py` the front of the engine, `p3_zv.py` the washer tank set and the loose ends, `tank44.py` the tank itself). `draft-4.3/`')
r('- `old-draft-4.2/` has the files','- `old-draft-4.3.1/` has the files that 4.4 replaced or dropped. `old-draft-4.2/` has the files')
r('with the engine covers on, from below,','with the engine covers on, of the front panel and fan, the front of the engine, the washer tank and its hoses, from below,')
r('headlight caps, hood latch cover and cable clamps','headlight caps, hood cable clamps')
r('tensioner caps, condenser spacers, strut caps','tensioner caps, strut caps')
r('**New in 4.2 and only as good','**New in 4.4 and approximate:** the lower cross member of the front panel (only its top edge shows), the hidden parts of the silver casting on the front of the engine, the blades, motor and ring of the electric fan (seen only through the grille), the lower ends of the fan\'s steel tube, the fan resistor\'s place. Engine-driven fan: BMW lists 420 mm, the scanned shroud leaves room for about 390, which is what is drawn. A tape across the shroud opening would settle it.\n\n**New in 4.2 and only as good')
r('the bracket 11361436071 of the cam adjuster, ','')
r('condenser and the ring, blades and motor of the electric fan, ','most of the condenser, ')
r('(washer tank, strut caps; off by default)','(strut caps, oil sticker; off by default)')
r('- **Washer tank** with cap, button and strainer, as an option that is off by default. This car has none.','- **Washer tank** with cap, button and strainer, then as an option (since 4.4 redrawn and always shown).')
r('the washer tank\'s level switch, ','')
r('- All 814 files are closed','- All 836 files are closed')
r('- The mirrored right-hand parts','- The 68 files of 4.4 were checked again against every other part and against the body, bumper, hood and headlights of the master model (washer tank: 6 mm to the hood\'s inner panel, 0.7 mm to the strut tower at its lug). Only parts that sit in each other overlap. Three places are left for the master model: its lower hood locks should follow the lock rings (about 5 mm outward, 8 mm forward), its hood release cable touches the fan grille, and its hood mat touches the pale condenser brackets.\n- The mirrored right-hand parts')
r('## Names dropped since draft 4.1\n','''## Names dropped since draft 4.3.1

| Old | Now |
|---|---|
| `hood-stop` | `condenser-mount-screws`, `condenser-spacers`, `condenser-grommets`, `condenser-body-nuts` |
| `cam-adjuster-plug`, `cam-adjuster-plug-clip` | `cam-adjuster-solenoid`, `cam-adjuster-cable` |

`headlight-knob` keeps its file name but is the threaded hood stop. `panel-plug-1` to `panel-plug-3` are the bolts of the hood locks.

## Names dropped since draft 4.1
''')
open('work/README44.md','w').write(s);print(len(s))
