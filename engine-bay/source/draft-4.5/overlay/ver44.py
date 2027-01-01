import os,filecmp,csv
from concurrent.futures import ThreadPoolExecutor as T
S='work/ex44/';D='engine-bay/'
J=[(k,f) for k in('stl','step','light-stl') for f in os.listdir(S+k)]
with T(8) as t:r=list(t.map(lambda a:os.path.getsize(D+a[0]+'/'+a[1])==os.path.getsize(S+a[0]+'/'+a[1]),J))
print(len(J),all(r),[len(os.listdir(D+k)) for k in('stl','step','light-stl')],len(list(csv.DictReader(open(D+'parts.csv')))),filecmp.cmp(D+'README.md','work/README44.md',False))
