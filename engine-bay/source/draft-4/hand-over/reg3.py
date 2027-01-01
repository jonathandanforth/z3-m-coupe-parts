"""draft 3 = new parts (cad3) + draft 2.1 parts moved to the new scan"""
import re,ast,os,sys
DROP=set('''valve-cover m-power-script coil-cover coil-cover-stripes'''.split())   # dress covers, now a switch
MOVE={}   # name or prefix* : (dx,dy,dz) after the base move
DROP|=set('''washer-tank washer-tank-cap washer-tank-mark control-box-seal control-unit-box control-unit-cover control-unit-cover-screw relay-cover jump-start-cover jump-start-plus jump-start-nut jump-start-cable secondary-air-pump pump-screw-1 pump-screw-2
 air-pump-hose air-pump-filter control-loom-grommet control-loom-outer control-loom-inner control-loom-bellows-outer control-loom-bellows-inner duct-bellows duct-loom engine-loom-right engine-loom-right-tag engine-plug-right engine-plug-boot ac-port-rear ac-port-rear-cap ac-port-front ac-port-front-cap
 valve-cover-ground tower-bolt ground-stud-rear-right ground-wire-rear-right right-fender-cable right-fender-harness right-harness-clip-1 right-harness-clip-2 right-harness-tag right-front-boot right-sensor-plug'''.split())
LONLY=set('fender-knob panel-plug-9'.split())   # parts whose right twin has its own drawing now
DROP|={'lifting-eye'}
DROP|=set('ac-label ac-label-print-1 ac-label-print-2 ac-label-print-3'.split())   # not on this car
DROP|=set('rear-solenoid rear-solenoid-body rear-solenoid-bracket rear-bracket-plugs'.split())   # it is the heater valve: heater-valve*
