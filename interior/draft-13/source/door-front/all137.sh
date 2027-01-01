cd work/w/b137; rm -f raw/*.ok
( python doors137.py > doors137.log 2>&1 && python join137.py > join.log 2>&1 && ( python m1.py > m1.log 2>&1 & python m4b.py > m4.log 2>&1 & wait ) ; echo main done >> m4.log ) &
( python parts137.py pocket > pocket.log 2>&1; python final137.py door_map_pocket > fin_door_map_pocket.log 2>&1 ) &
( python parts137.py insert > insert.log 2>&1; python final137.py door_insert_front > fin_door_insert_front.log 2>&1; python parts137.py strip > strip.log 2>&1; python final137.py door_molding > fin_door_molding.log 2>&1 ) &
( while [ ! -e raw/door_panel_main.ok ]; do sleep 1; done; python roll137.py > roll137.log 2>&1 ) &
wait; echo ALL >> m4.log
