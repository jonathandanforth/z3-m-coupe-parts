"""All dashboard parts as named solids in the master car axes."""
from pods import *
from brep import *
import pickle, time, json, os, sys
from shapely.ops import unary_union
from shapely import affinity
from OCP.BRepTools import BRepTools
T0_ = time.time()
d, p = pickle.load(open('pods.pkl', 'rb'))
PARTS = {}
ONLY = set(os.environ.get('ONLY', '').split(',')) - {''}

def put(n, title, s, col, pair=False, src='photo', keep=0.02):
    if ONLY and n not in ONLY:
        return
    s = s()
    q = main(s, keep) if not isinstance(s, list) else [x for y in s for x in main(y, keep)]
    PARTS[n] = dict(title=title, solids=q, col=col, src=src)
    print(f'{time.time() - T0_:6.1f}', n, len(q), [round(vol(x) / 1000.0, 1) for x in q], all((BRepCheck_Analyzer(x).IsValid() for x in q)), flush=True)

def flat(g, P):
    a, b, _ = g.to(np.asarray(P, float))
    return np.c_[a, b]

def poly(g, P):
    return Polygon(flat(g, P)).buffer(0)

def px(g, uv, n=0, k='linear'):
    uv = np.array(uv, float)
    if n:
        from scipy.interpolate import CubicSpline
        c = np.r_[uv, uv[:1]]
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]
        uv = CubicSpline(s, c, bc_type='periodic')(np.linspace(0, s[-1], n + 1)[:-1])
    P, ok = g.hit(uv)
    assert ok.all(), uv[~ok]
    return P
rnd = lambda P, r: P.buffer(-r, quad_segs=10).buffer(2 * r, quad_segs=10).buffer(-r, quad_segs=10)
LOC = type('G', (), {'Q': np.array([0, 1.0, 0]), 'D': np.array([0, 0, 1.0])})

class Plane:

    def __init__(s, P, out=(0, 0.8, 0.6)):
        P = np.asarray(P, float)
        s.o = P.mean(0)
        n = np.linalg.svd(P - s.o)[2][2]
        n = n if n @ np.array(out) > 0 else -n
        u = np.cross([0, 0, 1.0], n)
        u /= np.linalg.norm(u)
        s.u = u
        s.n = n
        s.v = np.cross(n, u)
        s.t = gp_Trsf()
        s.t.SetTransformation(gp_Ax3(P3(s.o), gp_Dir(*map(float, n)), gp_Dir(*map(float, u))), gp_Ax3())

    def to(s, P):
        q = np.asarray(P) - s.o
        return np.c_[q @ s.u, q @ s.v]

    def pr(s, poly, z0, z1):
        return [mv(x, s.t) for x in prism(LOC, poly, z0, z1)]
BLK = '232528'
BLK2 = '1b1c1f'
BRS = 'c9a23a'
SK = 3.0
dS, pS = (layer(d, 0, -SK, 2), layer(p, 0, -SK, 2))
dA, pA = (layer(d, 120, -SK - 0.15, 2, 'D'), layer(p, 120, -SK - 0.15, 2, 'D'))
under = lambda s, A: [y for x in (s if isinstance(s, list) else [s]) for y in main(cut(x, [A]))]
Z = pad
seamL = SM.copy()
k = np.where(SM[:, 0] < 520)[0]
sL = SM[k][::3]
G = 1.2

def padpoly():
    b = np.linspace(-518, 518, 70)
    back = np.c_[b, -yb(b) - 0.8]
    f = np.c_[sL[:, 0], -sL[:, 1]]
    f = f[f[:, 0] < 517]
    f[0] = (102.5, -1077)
    R_ = f[::-1]
    L_ = f * [-1, 1]
    return Polygon(np.vstack([back, [[518, -SM[k[-1], 1]]], R_, L_, [[-518, -SM[k[-1], 1]]]])).buffer(0)
PP = padpoly()
padslab = layer(Z, 0, -4, 1)
body = main(common(padslab, prism(Z, PP.buffer(-G / 2, join_style=2), 600, 1100)))[0]
ring = []
for sx in (1, -1):
    a = np.c_[SM[4:k[-1]:3, 0] * sx, -SM[4:k[-1]:3, 1]]
    l = LineString(a)
    fl = l.buffer(15, cap_style=2)
    fl = fl.intersection(unary_union([PP.buffer(-1), affinity.translate(l.buffer(20, cap_style=2), 4 * sx, -4)]))
    ring.append(fl)
LIP = [box(-102, 1072.5, 802, 102, 1076.3, 814)]
house = cut(box(-107.5, 985, 744, 107.5, 1072, 808), [box(-101.5, 980, 752.5, 101.5, 1090, 805.5)])
rails = [box(-102, 1074, z, 102, 1080, z + 3) for z in (744, 750.2)]
hp = cut(rbox(204, 54, 22, 0, 3), [rbox(188, 44, 20, -1, 4)])
t = gp_Trsf()
t.SetTransformation(gp_Ax3(gp_Pnt(0, 1000, 779), gp_Dir(0, 1, 0), gp_Dir(-1, 0, 0)), gp_Ax3())
mouth = mv(hp, t)
padc = layer(Z, 100, -3.9, 1, 'D')
hs = main(cut(cut(cut(fuse(house, rails + [mouth]), [padc]), [dA]), [pA]))
lip = main(cut(LIP[0], [padc]))
put('dash_body', 'Dashboard, main pad and center vent housing', lambda: fuse(body, hs + lip), BLK)
FL = []
for fl in ring:
    s = common(layer(Z, -4.05, -6.6, 1), prism(Z, fl, 600, 1100))
    FL += main(s)
low = d.low
stalk = on(np.array([(897, 861), (937, 861)], float), y=1094.0)
stalk = d.lift(stalk)

def outline(g, sx, extra=[]):
    m = np.array([sx, 1, 1.0])
    s = SM[3:-1:3] * m
    e = dens(END[1:], 16) * m
    o = np.vstack([s, END[:1] * m, e, g.low[3::3], extra])
    return poly(g, o)
OD = outline(d, 1, stalk).buffer(-G / 2, join_style=2)
tab = poly(d, px(d, [(259, 850), (263, 877), (300, 875), (420, 868), (505, 860), (503, 835), (400, 836), (300, 838)]))
OD = unary_union([OD, tab]).buffer(0)
inst = Polygon(flat(d, d.edge))
c = inst.centroid
instcut = affinity.scale(inst, 0.985, 0.955)
OUTD = [(212, 692), (222, 679), (246, 661), (280, 645), (312, 634.5), (334, 633), (338, 642), (331, 660), (317, 681), (305, 694), (290, 698.5), (255, 698.5), (222, 697.5)]
OUTP = [(1637, 586), (1648, 585.5), (1672, 592), (1703, 601), (1731, 612), (1747, 621), (1747, 628.5), (1733, 632), (1705, 632.5), (1684, 631), (1668, 619), (1650, 602)]
SVD = [(152, 742), (300, 736), (318, 741), (326, 765), (329, 796), (339, 822), (300, 827), (169, 838)]
SVP = [(1801, 660), (1786, 744), (1689, 743), (1696, 700), (1693, 664)]

def outplane(uv, n):
    from scipy.interpolate import CubicSpline
    q = np.array(uv, float)
    if n:
        c = np.r_[q, q[:1]]
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]
        q = CubicSpline(s, c, bc_type='periodic')(np.linspace(0, s[-1], n + 1)[:-1])
    A = mir(np.array([[616, 891, 794], [525, 866, 826], [544, 919, 795]], float))
    m = np.cross(A[1] - A[0], A[2] - A[0])
    r = ray(q)
    return C + r * ((A[0] - C) @ m / (r @ m))[:, None]
oP = outplane(OUTP, 120)
oD = d.lift(mir(oP))
oP = p.lift(oP)
vD, vP = (px(d, SVD), px(p, SVP))
PK = [px(d, q) for q in ([(394, 804), (476, 800), (485, 832), (413, 840)], [(754, 790), (838, 787), (836, 816), (764, 822)])]
sl = px(d, [(914, 828), (928, 826), (928, 850), (916, 852)])

def rp(g, P, r):
    return rnd(poly(g, P), r)
hD = [instcut, poly(d, oD), rp(d, vD, 5).buffer(-1.2)] + [rp(d, q, 3) for q in PK] + [rp(d, sl, 1)]
cov = main(common(dS, prism(d, OD.difference(unary_union(hD)), 900, 1650)))
put('driver_cover', 'Instrument surround, driver side (51458399919)', lambda: cov[0], BLK)
for i, q in enumerate(PK):
    pl = Plane(q, (0, 1, 0.1))
    w = rnd(Polygon(pl.to(q)), 3)
    o = pl.pr(w.buffer(2), -24, 30)[0]
    o = cut(o, pl.pr(w.buffer(-0.2), -22, 40))
    put(f'switch_pocket_{i + 1}', f'Switch pocket {i + 1}, lower edge', lambda: under(o, dA), BLK2, keep=0.1)
ed = d.ev(*np.array(affinity.scale(inst, 0.985, 0.955).buffer(-0.6).exterior.coords)[:-1].T)
ed = ed[::max(1, len(ed) // 160)]
plI = Plane(ed, (0, 1, 0.1))
e2 = Polygon(plI.to(ed))
e2 = e2.buffer(2.2)

def rg(k, off, z):
    q = np.array(affinity.scale(e2, k, k).buffer(off).exterior.coords)[:-1]
    m = np.linspace(0, len(q), 161)[:-1].astype(int)
    q = q[m]
    return plI.o + q @ np.array([plI.u, plI.v]) + plI.n * z
tun = cut(loft([rg(1, 0, 40), rg(1, 0, -6), rg(0.985, 0, -85)]), [loft([rg(1, -2.2, 45), rg(1, -2.2, -6), rg(0.985, -2.2, -90)])])
put('instrument_tunnel', 'Instrument opening, inner sleeve', lambda: under(tun, dA), BLK2)
pl = on(np.array([(530, 640), (646, 638), (650, 703), (584, 706), (585, 757), (531, 759)], float), y=1000.0)
q = Polygon(np.c_[pl[:, 0], pl[:, 2]])
g2 = type('G', (), {'Q': np.array([0, 0, 1.0]), 'D': np.array([0, 1.0, 0])})
put('instrument_plate', 'Instrument mounting plate', lambda: prism(g2, q, 998, 1000.5), BLK2)

def clip(P, n, up=(0, 0, 1)):
    n = np.array(n, float)
    n /= np.linalg.norm(n)
    u = np.cross(up, n)
    u /= np.linalg.norm(u)
    t = gp_Trsf()
    t.SetTransformation(gp_Ax3(P3(P), gp_Dir(*map(float, n)), gp_Dir(*map(float, u))), gp_Ax3())
    s = fuse(box(-7, -8.5, 0.2, 7, 8.5, 1.2), [box(-7, 7.5, -6, 7, 8.5, 1.2), box(-7, -8.5, -6, 7, -7.5, 1.2), cyl((0, 0, 1), (0, 0, 1), 4, 1.2)])
    s = cut(s, [cyl((0, 0, -3), (0, 0, 1), 2.1, 9)])
    return mv(s, t)

def skinn(g, P):
    a, b, _ = g.to(np.asarray(P)[None])
    e = 0.5
    X = g.ev(a, b)[0]
    n = np.cross(g.ev(a + e, b)[0] - X, g.ev(a, b + e)[0] - X)
    return (X, n / np.linalg.norm(n))
cl = []
for uv in ((271, 868), (492, 853)):
    X = px(d, [uv])[0] + [0, 1.2, 0]
    cl.append(clip(X, (0.35 if uv[0] < 300 else 0.3, 1, 0)))
X = on(np.array([[775.0, 836]]), y=1078.0)[0]
cl.append(clip(X, (0, 1, 0.1)))
for uv in ((538, 603), (690, 600)):
    cl.append(clip(on(np.array([uv], float), y=1040.0)[0], (0, 1, 0.25)))
X = on(np.array([[1213.0, 840]]), y=1086.0)[0]
cl.append(clip(X, (0.35, 1, 0.1)))
put('spring_nuts', 'Spring nut clip', lambda: cl, BRS)
lg = []
for uv, y, g, A in (((775, 836), 1078.0, d, dA), ((1213, 840), 1086.0, p, pA)):
    X = on(np.array([uv], float), y=y)[0]
    lg += [box(X[0] - (26 if uv[0] > 1000 else 9), X[1] - 3.2, X[2] - 10, X[0] + 9, X[1] - 0.4, X[2] + 26)]
lg = [main(cut(x, [A]))[0] for x, A in zip(lg, (dA, pA))]
put('clip_legs', 'Clip leg, lower edge', lambda: lg, BLK2)
st = p.lift(on(np.array([(1239, 838)], float), y=1094.0))
OP = outline(p, -1, np.vstack([p.lift(on(np.array([(1266, 836.0)]), y=1093.0)), st])).buffer(-G / 2, join_style=2)
lid = Polygon(flat(p, p.lid))
hP = [lid.buffer(1.2), poly(p, oP), rp(p, vP, 4).buffer(-1.2)]
put('passenger_cover', 'Dash cover, passenger side (51458399940)', lambda: main(common(pS, prism(p, OP.difference(unary_union(hP)), 900, 1650)))[0], BLK)
put('airbag_lid', 'Passenger airbag lid (51458401073)', lambda: main(common(layer(p, 0.4, -3.4, 2), prism(p, lid.buffer(-0.9), 900, 1650)))[0], '26282b')
flg = main(common(layer(p, -3.6, -6, 2), prism(p, lid.buffer(13).difference(lid.buffer(-9)).intersection(OP.buffer(-3)), 900, 1650)))
flg = [x for x in flg]
put('airbag_lid_frame', 'Airbag lid, seat behind the gap', lambda: cut(flg[0], prism(p, poly(p, oP).buffer(4), 900, 1650)), BLK2)
BARS = [((1653, 619), (1675, 589)), ((1668, 626), (1690, 594)), ((1683, 630), (1704, 599)), ((1698, 633), (1718, 605)), ((1712, 634), (1731, 610))]

def outlet(P, A, sx):
    pl = Plane(P, (0, 0.5, 0.8))
    w = Polygon(pl.to(P)).buffer(-0.7)
    i = w.buffer(-4)
    fr = under(pl.pr(w.buffer(4).difference(i), -15, 12), A)[0]
    L = []
    f = lambda uv: pl.to((lambda q: q if sx < 0 else mir(q))(outplane(uv, 0)))
    for ab in BARS:
        L += pl.pr(LineString(f(list(ab))).buffer(1.3, cap_style=2).intersection(w.buffer(-3)), -13, -2.5)
    L += pl.pr(Polygon(f([(1725, 600), (1752, 600), (1752, 640), (1725, 640)])).intersection(w.buffer(-3)), -7, -4)
    L += pl.pr(w.buffer(-0.2).difference(w.buffer(-2.4)), -8, -0.4)
    return fuse(fr, L)
put('window_outlet_left', 'Side window outlet, left (64228399935)', lambda: outlet(oD, dA, 1), BLK2)
put('window_outlet_right', 'Side window outlet, right (64228399936)', lambda: outlet(oP, pA, -1), BLK2)

def louvre(pl, w, n, deep=46, div=None, tilt=-14, A=None, wf=None):
    i = w.buffer(-5, join_style=2)
    fr = pl.pr(w.difference(i), -deep, -1)[0]
    x0, y0, x1, y1 = i.bounds
    L = []
    ys = np.linspace(y0, y1, n + 2)[1:-1]
    for y in ys:
        s = sbox_(x0 - 1.5, y - 9, x1 + 1.5, y + 9).intersection(i.buffer(1.5))
        q = box(float(s.bounds[0]), -0.8, -11, float(s.bounds[2]), 0.8, 11)
        t = gp_Trsf()
        t.SetRotation(gp_Ax1(gp_Pnt(0, 0, 0), gp_Dir(1, 0, 0)), np.radians(tilt))
        q = mv(q, t)
        t = gp_Trsf()
        t.SetTranslation(gp_Vec(0, float(y), -16))
        L.append(mv(mv(q, t), pl.t))
    for x in div or []:
        L.append(mv(box(x - 4.5, y0 - 1, -30, x + 4.5, y1 + 1, -3), pl.t))
        L.append(mv(cyl((x - 2.5, (y0 + y1) / 2, -9), (1, 0, 0), 10, 5), pl.t))
    if A is not None:
        L += under(pl.pr((wf or w).buffer(6).difference(i), -22, 14), A)[:1]
    return fuse(fr, L)
from shapely.geometry import box as sbox_
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon, BRepBuilderAPI_MakeFace

def sharp(poly, h0, h1):
    polys = [poly] if poly.geom_type == 'Polygon' else list(poly.geoms)
    o = []
    for P in polys:
        P = P.simplify(0.01)

        def wire(r):
            m = BRepBuilderAPI_MakePolygon()
            [m.Add(gp_Pnt(float(x), float(y), float(h0))) for x, y in list(r.coords)[:-1]]
            m.Close()
            return m.Wire()
        from shapely.geometry.polygon import orient
        P = orient(P)
        f = BRepBuilderAPI_MakeFace(wire(P.exterior))
        for q in P.interiors:
            f.Add(wire(q))
        o.append(pos(BRepPrimAPI_MakePrism(f.Face(), gp_Vec(0, 0, float(h1 - h0))).Shape()))
    return o

def vent(pl, w, windows, wheel, A=None, deep=46, n=7, crown=4.5, flange=None):
    x0, y0, x1, y1 = w.bounds
    ym = (y0 + y1) / 2
    H = (y1 - y0) / 2
    R = (H * H + crown * crown) / (2 * crown)
    zc = 1.5 - R
    zf = lambda y: zc + np.sqrt(max(R * R - (y - ym) ** 2, 1))
    loc = lambda s: mv(s, pl.t)
    at = lambda P, x=None, y=None: (lambda q: (q.bounds[1], q.bounds[3]) if x is not None else (q.bounds[0], q.bounds[2]))(P.intersection(LineString([(x, -500), (x, 500)] if x is not None else [(-500, y), (500, y)])))
    ya = np.linspace(y0 - 3, y1 + 3, 41)
    t = gp_Trsf()
    t.SetTransformation(gp_Ax3(gp_Pnt(0, 0, 0), gp_Dir(1, 0, 0), gp_Dir(0, 1, 0)), gp_Ax3())
    face = mv(sharp(Polygon(np.r_[np.c_[ya, [zf(y) for y in ya]], [[y1 + 3, -deep - 3], [y0 - 3, -deep - 3]]]), x0 - 6, x1 + 6)[0], t)
    body = main(common(sharp(w, -deep, 8)[0], [face]))[0]
    wh0, wh1 = wheel
    cuts = []
    add = []
    OP = []
    for a, b_ in windows:
        o = w.buffer(-4.6).intersection(affinity.translate(w, 0, -6)).intersection(sbox_(a, -300, b_, 300))
        OP.append(o.buffer(-1.6).buffer(1.6))
        cuts += sharp(OP[-1], -deep - 2, 8)
    xm = (wh0 + wh1) / 2
    wy0, wy1 = at(w, x=xm)
    ws = sbox_(wh0, wy0 + 5, wh1, wy1 - 5.6).buffer(-1.4).buffer(1.4)
    cuts += sharp(ws, -deep + 3, 8)
    body = cut(body, cuts)
    hw = (wy1 - wy0 - 10.6) / 2
    yw = (wy0 + wy1 - 0.6) / 2
    for o in OP:
        a, lo, b_, hi = o.bounds
        a0, b0 = (a, b_)
        ys = np.linspace(lo, hi, n + 2)[1:-1]
        for k, y in enumerate(ys):
            a, b_ = at(o, y=y)
            q = fuse(box(a - 0.6, -0.7, -13, b_ + 0.6, 0.7, -1), [cyl((a - 0.6, 0, -1), (1, 0, 0), 0.95, b_ - a + 1.2)])
            t = gp_Trsf()
            t.SetRotation(gp_Ax1(gp_Pnt(0, 0, 0), gp_Dir(1, 0, 0)), np.radians(-12))
            q = mv(q, t)
            t = gp_Trsf()
            t.SetTranslation(gp_Vec(0, float(y), float(zf(y) - 1.7)))
            add.append(mv(q, t))
            if k == n // 2:
                xs = a + (b_ - a) * 0.36
                z = float(zf(y))
                add.append(box(xs - 8, y - 2.1, z - 8, xs + 8, y + 2.1, z - 0.2))
                add += [box(xs + d - 0.45, y - 2.1, z - 1, xs + d + 0.45, y + 2.1, z + 0.6) for d in np.arange(-6.6, 7, 2.2)]
        a, b_ = (a0, b0)
        m = max(3, int(round((b_ - a) / 12)))
        vy = lambda x: at(o, x=x)
        add += [box(x - 0.6, vy(x)[0] - 0.6, -34, x + 0.6, vy(x)[1] + 0.6, -19) for x in np.linspace(a, b_, m + 2)[1:-1]]
    rw = min(hw + 3, 27)
    cz = float(zf(yw)) + 1.6 - rw
    W = cyl((wh0 + 0.5, yw, cz), (1, 0, 0), rw, wh1 - wh0 - 1)
    g = []
    for th in np.radians(np.arange(-54, 55, 6)):
        g.append(cyl((wh0, yw + (rw + 0.35) * np.sin(th), cz + (rw + 0.35) * np.cos(th)), (1, 0, 0), 0.7, wh1 - wh0))
    W = cut(W, g)
    add += [W, cyl((wh0 - 1.5, yw, cz), (1, 0, 0), 2.2, wh1 - wh0 + 3)]
    y0, y1 = (wy0, wy1)
    o = LineString([(1.5 * np.cos(t) * 0.62 + xm, 1.5 * np.sin(t) + y1 - 2.9) for t in np.linspace(0, 2 * np.pi, 25)]).buffer(0.3)
    z = float(zf(y1 - 2.9))
    add += [sharp(o, z - 1.2, z + 0.3)[0], box(xm - 0.35, y0 + 1.2, float(zf(y0 + 2.6)) - 1.2, xm + 0.35, y0 + 3.9, float(zf(y0 + 2.6)) + 0.3)]
    s = fuse(body, add)
    s = loc(s)
    if flange is not None:
        c_ = TopoDS_Shape()
        BRepTools.Read_s(c_, f'out/{flange}.0.brep', BRep_Builder())
        s = main(cut(s, [c_]), 0.03)[0]
        s = fuse(s, under([mv(x, pl.t) for x in sharp(fl_(w).difference(w.buffer(-3.4, join_style=2)), -29, 14)], A)[:1])
    return s
plD = Plane(vD, (0, 1, 0))
wD = rnd(Polygon(plD.to(vD)), 4).buffer(-2.4)
sgn = np.sign(plD.u[0])
half = sbox_(-300, -300, 300, 300)
x0, _, x1, _ = wD.bounds
cutx = x1 - (x1 - x0) * 0.68 if sgn > 0 else x0 + (x1 - x0) * 0.68
out = wD.intersection(sbox_(cutx + 0.6, -300, 300, 300) if sgn > 0 else sbox_(-300, -300, cutx - 0.6, 300))
inn = wD.difference(sbox_(cutx - 0.6, -300, 300, 300) if sgn > 0 else sbox_(-300, -300, cutx + 0.6, 300))
fl_ = lambda w: w.buffer(9, join_style=2) if w is OUT_ else w.buffer(9.7, join_style=2) if True else w.buffer(9, join_style=2).intersection(sbox_(cutx + 0.6, -300, 300, 300) if sgn > 0 else sbox_(-300, -300, cutx - 0.6, 300))
OUT_ = rnd(out, 2)

def side(pl, w, sg, nm, t_, A):
    a, _, b_, _ = w.bounds
    c = 1 if (pl.u[0] > 0) == (sg > 0) else -1
    if c > 0:
        wh = (a + 4, a + 12)
        win = [(a + 16, b_ - 6)]
    else:
        wh = (b_ - 12, b_ - 4)
        win = [(a + 6, b_ - 16)]
    put(nm, t_, lambda: vent(pl, w, win, wh, A=A, n=6, flange='driver_cover' if sg > 0 else 'passenger_cover'), BLK2, src='photo')
side(plD, OUT_, 1, 'side_vent_left', 'Side air vent, left (64228397715)', dA)

def switch():
    ic = inn.centroid
    up_ = inn.intersection(sbox_(-300, ic.y + 2, 300, ic.y + 16)).bounds
    X, Y = ((up_[0] + up_[2]) / 2, ic.y + 9)
    kr = min(15.5, (up_[2] - up_[0]) / 2 - 1.5) / 15.5
    print('knob', kr)
    base = [mv(x, plD.t) for x in sharp(rnd(inn, 2), -24, -1)][0]
    base = cut(base, [mv(x, plD.t) for x in sharp(inn.buffer(-2.2, join_style=2), -26, -3.5)])
    rg_ = lambda r, q=48: Polygon([(X + r * np.cos(t), Y + r * np.sin(t)) for t in np.linspace(0, 2 * np.pi, q + 1)[:-1]])
    k = [mv(cyl((X, Y, -6), (0, 0, 1), 15.5 * kr, 6.2), plD.t), mv(cyl((X, Y, -3), (0, 0, 1), 13 * kr, 9.5), plD.t)]
    s = fuse(base, k)
    s = cut(s, [mv(cut(cyl((X, Y, 1.6), (0, 0, 1), 14.2 * kr, 0.9), [cyl((X, Y, 1), (0, 0, 1), 12.2 * kr, 3)]), plD.t)] + [mv(cyl((X + 13.3 * kr * np.cos(t), Y + 13.3 * kr * np.sin(t), 2.5), (0, 0, 1), 0.8, 9), plD.t) for t in np.linspace(0, 2 * np.pi, 25)[:-1]])
    grip = [mv(box(X - 12 * kr, Y - 2.6, 5, X + 12 * kr, Y + 2.6, 11), plD.t), mv(box(X - 0.5, Y + 3.5, 6, X + 0.5, Y + 11 * kr, 6.9), plD.t)]
    b = [mv(rboxat(X + d, Y - 25, 11 * kr, 7.5), plD.t) for d in (-6.3 * kr, 6.3 * kr)]
    s = fuse(s, grip + b)
    c_ = TopoDS_Shape()
    BRepTools.Read_s(c_, 'out/driver_cover.0.brep', BRep_Builder())
    s = main(cut(s, [c_]), 0.03)[0]
    q = inn.buffer(9, join_style=2).intersection(sbox_(-300, -300, cutx - 0.6, 300) if sgn > 0 else sbox_(cutx + 0.6, -300, 300, 300)).difference(inn.buffer(-2, join_style=2))
    return fuse(s, under([mv(x, plD.t) for x in sharp(q, -24, 14)], dA)[:1])

def rboxat(x, y, w, h):
    return sharp(sbox_(x - w / 2, y - h / 2, x + w / 2, y + h / 2).buffer(-1).buffer(1), -5, 1.4)[0]
put('light_switch', 'Light switch panel and knob', lambda: switch(), BLK2, src='drawing')
plP = Plane(vP, (0, 1, 0))
wP = rnd(Polygon(plP.to(vP)), 4).buffer(-2.4)
side(plP, wP, -1, 'side_vent_right', 'Side air vent, right (64228397716)', pA)
cv = np.array([[100, 1077, 804.5], [-100, 1077, 804.5], [-100, 1078, 754], [100, 1078, 754.0]])
plC = Plane(cv, (0, 1, 0))
put('center_vent', 'Center air vent (64228397713)', lambda: vent(plC, rnd(Polygon(plC.to(cv)), 3).buffer(-0.3), [(-93, -7.5), (7.5, 93)], (-4, 4), deep=60), BLK2, src='photo')
S_ = HF(0, (-640, 640), (-860, -560), 5)
xx = np.linspace(-620, 620, 120)
wd = lambda x: np.interp(np.abs(x), [0, 300, 480, 600], [54, 50, 36, 22])
for f, dz in ((0, 0), (0.35, 1.5), (0.7, 1), (1, -5)):
    S_.add(np.c_[xx, yb(xx) - 1.2 - f * wd(xx), zb(xx) + dz * wd(xx) / 54], 0.6)
S_.solve()
b = np.linspace(-598, 598, 90)
bi = np.sort(np.r_[b, [-519.6, -519.2, 519.2, 519.6]])
yi = np.where(np.abs(bi) > 519.4, np.maximum(yb(bi) - 0.8, np.interp(np.abs(bi), SM[:, 0], SM[:, 1]) - 1.4), yb(bi) - 0.8)
st = Polygon(np.r_[np.c_[bi, -yi], np.c_[b, -yb(b) + wd(b)][::-1]])
mid = lambda x, f: np.c_[x, -(yb(x) - f * wd(x))]
slots = [LineString(mid(np.linspace(x - 46, x + 46, 14), 0.42)).buffer(3.2) for c_ in (66, 176, 350, 458) for x in (c_, -c_)]
caps = [(0, 0.45), (258, 0.45), (-258, 0.45), (548, 0.5), (-548, 0.5)][:1] + [(548, 0.5), (-548, 0.5)]
hol = [Polygon([(x + 9 * np.cos(t), mid(np.array([x]), f)[0, 1] + 9 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 40)[:-1]]) for x, f in caps]
sls = layer(S_, 0, -3, 1)
for nm, t_, a, b_ in (('defrost_strip_left', 'Defroster strip, left', 299.8, 640), ('defrost_strip_center', 'Defroster strip, center', -298.2, 298.2), ('defrost_strip_right', 'Defroster strip, right', -640, -299.8)):
    q = st.intersection(sbox_(a, -1000, b_, -500)).difference(unary_union(slots + hol))
    put(nm, t_, lambda: main(common(sls, prism(S_, q, 600, 1100))), BLK)
sc = []
for x, f in caps:
    q = mid(np.array([x]), f)[0]
    X = S_.ev(q[:1], q[1:])[0]
    a_, b_ = (S_.f.ev(q[0], q[1], dx=1), S_.f.ev(q[0], q[1], dy=1))
    n = np.array([-a_, b_, 1.0])
    n /= np.linalg.norm(n)
    sc.append(cyl(X - n * 2.4, n, 8.2, 2.9))
put('dash_screw_cap', 'Dash screw cap (51458399931)', lambda: sc, BLK2)
if FL:
    put('cover_flange', 'Dashboard, screw flange under the covers', lambda: [main(cut(cut(x, [dS]), [pS]))[0] for x in FL], BLK2)
os.makedirs('out', exist_ok=True)
for n, q in PARTS.items():
    for i, s in enumerate(q['solids']):
        BRepTools.Write_s(s, f'alt29/{n}.{i}.brep')
        BRepMesh_IncrementalMesh(s, 0.25, False, 0.2, True)
        w = StlAPI_Writer()
        w.ASCIIMode = False
        w.Write(s, f'alt29/{n}.{i}.stl')
    json.dump(dict(title=q['title'], n=len(q['solids']), col=q['col'], src=q['src']), open(f'alt29/{n}.json', 'w'))
print('total', time.time() - T0_)
