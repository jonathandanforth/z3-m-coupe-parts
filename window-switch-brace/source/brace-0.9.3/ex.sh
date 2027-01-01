cd project/work2/31bc1967; CAD=$(cat work/w/cadpath2); python3 gen/make.py gen/out
for v in brace brace_torn brace_front brace_both; do cp gen/out/*.part.txt gen/w_$v/; cp gen/tool.txt gen/w_$v/setting_tool.part.txt; ( timeout 100 $CAD model.export $PWD/gen/w_$v "{\"body\":\"brace_right\",\"file\":\"$PWD/x/v_$v.stl\"}" > x/ex_$v.log 2>&1 ) & done
( timeout 100 $CAD model.export $PWD/gen/w_brace "{\"body\":\"tool_right\",\"file\":\"$PWD/x/tool_right.stl\"}" > x/ex_tool.log 2>&1 ) & wait
grep -h "ERROR" x/ex_*.log | grep -v "build_it" | cut -c1-300; python3 - <<'P'
import trimesh
for n in('v_brace','v_brace_torn','v_brace_front','v_brace_both','tool_right'):
    m=trimesh.load(f'project/work2/31bc1967/x/{n}.stl');print(n,m.bounds.round(2).tolist(),m.is_watertight,len(m.split()),round(m.volume))
P
