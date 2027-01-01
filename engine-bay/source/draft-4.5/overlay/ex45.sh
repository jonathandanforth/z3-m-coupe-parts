mkdir -p work/ex45; python3 - <<'P'
import sys,csv;sys.path.insert(0,'project/w/s2');from col45 import col
R=list(csv.DictReader(open('work/ex44/parts.csv')))
for r in R:r['color']=col(r['name'],r['color'],r['material'])
w=csv.DictWriter(open('work/ex45/parts.csv','w'),R[0].keys());w.writeheader();w.writerows(R)
P
