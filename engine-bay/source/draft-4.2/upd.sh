# upd.sh names: light meshes, then copy the parts into d3
cd project/w/cad3; timeout 100 python3 light.py "$@" | tail -2 | cut -c1-300
for n in "$@"; do cp out/$n.stl ../d3/stl/; cp out/$n.step ../d3/step/; cp light/$n.stl ../d3/light/; done
