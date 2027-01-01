"""Lofts through open skins; shared by the trims."""
from base import *
def sloft(secs,k,ruled=False):
    W=[]
    for s in secs:
        a=[Vector(*map(float,p)) for p in s[:k]]; b=[Vector(*map(float,p)) for p in s[k:]]; W.append(Wire([Edge.make_spline(a),Edge.make_line(a[-1],b[0]),Edge.make_spline(b),Edge.make_line(b[-1],a[0])]))
    return Solid.make_loft(W,ruled)
