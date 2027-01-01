from wcad import rd as _rd,smap
from OCP.TopAbs import TopAbs_SOLID
def rd(f): return smap(_rd(f),TopAbs_SOLID)
