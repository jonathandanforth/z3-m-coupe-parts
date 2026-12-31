#!/usr/bin/env python3
"""Printability + accuracy checker for STL parts (FDM; Bambu P1S defaults).

Slices parts the way a slicer does (print orientation, z up, bed at z=0)
and reports what will need supports or fail:

  - mesh health: watertight, winding, inverted, separate bodies
  - bed fit (256 x 256 x 256 mm default) and first-layer contact
  - ISLANDS: material that starts in mid-air (tracked across layers, so a
    one-layer facet speck is ignored but a floating feature is caught)
  - OVERHANGS past the allowed angle (default 45 deg from vertical);
    short spans anchored on two sides are reported as BRIDGES instead
  - THIN walls / features narrower than two extrusion lines
  - --assembly: parts share one origin (AMS color parts, or mating parts
    shown assembled). Checks pairwise overlap, then slices the union as
    ONE print. Per-part island/overhang checks are skipped there because
    one color is legitimately held up by another.
  - --separate: with --assembly, ALSO slice each part on its own, dropped
    to the bed (for parts that will print as separate pieces).
  - --section Z: measure the cross-section at height Z (outer size and
    every hole) to verify fits against the spec.

Exit code 1 on any FAIL.
  check_print.py part.stl
  check_print.py a.stl b.stl --assembly
  check_print.py part.stl --section 20
"""
import argparse, math, sys
import numpy as np
import trimesh
from shapely.geometry import Polygon
from shapely.ops import unary_union

BED = (256.0, 256.0, 256.0)

# ------------------------------------------------------------------ geometry
def load(path):
    m = trimesh.load(path, force="mesh")
    m.metadata["name"] = path.split("/")[-1]
    return m

def to_geom(path2d):
    if path2d is None:
        return Polygon()
    try:
        polys = [p for p in path2d.polygons_full if p is not None and p.area > 1e-6]
        return unary_union([p.buffer(0) for p in polys]) if polys else Polygon()
    except Exception:
        g = Polygon()  # even-odd fill of every closed loop
        for p in path2d.polygons_closed:
            if p is not None:
                g = g.symmetric_difference(p.buffer(0))
        return g

def parts(g):
    if g is None or g.is_empty:
        return []
    return [x for x in g.geoms if not x.is_empty and x.area > 0] if hasattr(g, "geoms") else [g]

def slice_layers(ms, lh):
    """Slice a mesh or list of meshes (union per layer). For a z-normal plane
    through the origin, section_multiplane's 2D frame is world XY."""
    ms = ms if isinstance(ms, list) else [ms]
    zmin = min(m.bounds[0][2] for m in ms)
    zmax = max(m.bounds[1][2] for m in ms)
    heights = np.arange(zmin + lh / 2, zmax, lh)
    per = []
    for m in ms:
        secs = m.section_multiplane(plane_origin=[0, 0, 0], plane_normal=[0, 0, 1],
                                    heights=list(heights))
        per.append([to_geom(x) for x in secs])
    # union per layer; close hairline seams where color parts meet
    layers = [unary_union([p[i] for p in per]).buffer(0.03, join_style=2).buffer(-0.03, join_style=2)
              if len(per) > 1 else per[0][i] for i in range(len(heights))]
    return heights, layers

def min_width(poly):
    try:
        r = poly.minimum_rotated_rectangle
        xs, ys = r.exterior.coords.xy
        return min(math.hypot(xs[i+1]-xs[i], ys[i+1]-ys[i]) for i in range(2))
    except Exception:
        return 0.0

def xy(p):
    c = p.centroid
    return f"({c.x:.1f}, {c.y:.1f})"

def touches(a, b, eps=0.02):
    return (not a.is_empty) and (not b.is_empty) and a.intersects(b) and a.intersection(b).area > eps

# ------------------------------------------------------------------ report
class Report:
    def __init__(self, name):
        self.name, self.items = name, []
    def add(self, level, msg):
        self.items.append((level, msg))
    def show(self):
        worst = "PASS"
        for lv, _ in self.items:
            if lv == "FAIL": worst = "FAIL"
            elif lv == "WARN" and worst != "FAIL": worst = "WARN"
        print(f"\n=== {self.name}: {worst}")
        for lv, msg in self.items:
            print(f"  [{lv}] {msg}")
        return worst

def cluster(events, dist=6.0, dz=3.0):
    feats = []
    for z, poly in events:
        c = poly.centroid
        for f in feats:
            if abs(f["z1"] - z) <= dz and math.hypot(f["x"]-c.x, f["y"]-c.y) <= dist + math.sqrt(f["area"]):
                f.update(z1=z, x=c.x, y=c.y, area=max(f["area"], poly.area),
                         n=f["n"]+1, w=max(f["w"], min_width(poly)), sum=f["sum"]+poly.area)
                break
        else:
            feats.append(dict(z0=z, z1=z, x=c.x, y=c.y, area=poly.area, sum=poly.area,
                              n=1, w=min_width(poly)))
    return feats

def summarise(rep, args, kind, level, events, extra=""):
    if not events:
        return
    feats = sorted(cluster(events), key=lambda f: -f["sum"])
    rep.add(level, f"{kind}: {len(feats)} feature(s){extra}")
    for f in feats[:args.max_list]:
        rep.add("    ", f"z {f['z0']:.1f}-{f['z1']:.1f} at ({f['x']:.1f}, {f['y']:.1f}): "
                       f"up to {f['area']:.1f} mm^2/layer over {f['n']} layer(s), width {f['w']:.1f} mm")
    if len(feats) > args.max_list:
        rep.add("    ", f"... {len(feats)-args.max_list} more")

# ------------------------------------------------------------------ checks
def health(m, rep, args, on_bed=True):
    if not m.is_watertight:
        rep.add("FAIL", "mesh is not watertight (holes / non-manifold edges)")
    if not m.is_winding_consistent:
        rep.add("FAIL", "inconsistent face winding")
    if m.is_watertight and m.volume < 0:
        rep.add("FAIL", "inverted normals (negative volume)")
    bodies = m.split(only_watertight=False)
    if len(bodies) > 1:
        sizes = sorted((round(float(abs(b.volume)), 1) for b in bodies), reverse=True)
        rep.add("INFO" if args.allow_multibody or args.assembly else "WARN",
                f"{len(bodies)} separate bodies (mm^3: {sizes[:8]})"
                + ("" if args.assembly or args.allow_multibody else
                   " - fine if intended, otherwise something isn't unioned"))
    ext = m.extents
    rep.add("INFO", f"size {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} mm, "
                    f"z {m.bounds[0][2]:.1f}-{m.bounds[1][2]:.1f}, volume {abs(m.volume)/1000:.1f} cm^3")
    if any(ext[i] > BED[i] for i in range(3)):
        rep.add("FAIL", f"does not fit the {BED[0]:.0f}x{BED[1]:.0f}x{BED[2]:.0f} bed")
    if on_bed and abs(m.bounds[0][2]) > 0.01:
        rep.add("WARN", f"lowest point is z={m.bounds[0][2]:.2f}; not on the bed")

def layer_checks(meshes, rep, args):
    lh = args.layer
    hs, layers = slice_layers(meshes, lh)
    if not layers or layers[0].is_empty:
        rep.add("FAIL", "nothing on the bed at the first layer"); return
    zspan = hs[-1] - hs[0]
    first = layers[0]
    fa = first.area
    rep.add("INFO", f"first-layer contact {fa:.0f} mm^2 in {len(parts(first))} region(s)")
    if zspan > 4 * math.sqrt(fa) and fa < 400:
        rep.add("WARN", f"tall on a small footprint ({fa:.0f} mm^2 for {zspan:.0f} mm): tip/wobble risk, add a brim")
    feet = [p for p in parts(first) if p.area < 4]
    if feet:
        rep.add("WARN", f"{len(feet)} point contact(s) < 4 mm^2 on the bed near " + ", ".join(xy(p) for p in feet[:5]))

    reach = lh * math.tan(math.radians(args.angle)) + args.tol
    overh, bridges, thin, islands, ledges = [], [], [], [], []
    ground = parts(first)        # regions connected to the bed
    floating = []                # live floating features
    prev = first
    for z, cur in zip(hs[1:], layers[1:]):
        # ---- islands: follow material that isn't connected to the bed
        new_ground, new_float, alive = [], [], set()
        for p in parts(cur):
            if any(touches(p, g) for g in ground):
                new_ground.append(p)      # grounded; any floating parent ends here
                continue
            par = [f for f in floating if touches(p, f["geom"])]
            if par:
                f = par[0]; alive.add(id(f))
                new_float.append(dict(f, geom=p, max=max(f["max"], p.area), n=f["n"] + 1))
            elif p.area > 1e-3:
                new_float.append(dict(geom=p, z0=z, max=p.area, n=1, at=p))
        for f in floating:
            if id(f) not in alive:
                islands.append(f)
        floating = new_float
        ground = new_ground
        # ---- overhang / bridge
        if not prev.is_empty and not cur.is_empty:
            sup = prev.buffer(reach, join_style=2)
            for p in parts(cur.difference(sup)):
                if p.area < args.min_area:
                    continue
                anchors = p.boundary.intersection(sup.buffer(0.05))
                n_anchor = len(parts(anchors.buffer(0.01))) if not anchors.is_empty else 0
                # >= 55% of the edge anchored = held on 3+ sides (U-strip or hole ceiling)
                held = anchors.length >= 0.55 * p.boundary.length
                if (n_anchor >= 2 or held) and min_width(p) <= args.bridge:
                    bridges.append((z, p))
                elif p.buffer(-args.ledge / 2).is_empty:
                    ledges.append((z, p))   # nowhere deeper than a ledge: perimeters hold it
                else:
                    overh.append((z, p))
        # ---- thin features (morphological opening)
        if args.min_wall > 0 and not cur.is_empty:
            r = args.min_wall / 2
            gone = cur.difference(cur.buffer(-r, join_style=1).buffer(r + 0.02, join_style=1))
            for p in parts(gone):
                if p.area > max(args.min_area, 1.0) and min_width(p) > 0.15:
                    thin.append((z, p))
        prev = cur
    islands += floating

    real = [f for f in islands if f["max"] >= args.island_area or f["n"] * lh >= 0.6]
    specks = len(islands) - len(real)
    if real:
        rep.add("FAIL", f"ISLANDS (start in mid-air, need support): {len(real)}")
        for f in sorted(real, key=lambda f: -f["max"])[:args.max_list]:
            rep.add("    ", f"starts z {f['z0']:.1f} at {xy(f['at'])}, floats {f['n']*lh:.1f} mm, "
                           f"grows to {f['max']:.1f} mm^2 before it joins")
    if specks:
        rep.add("INFO", f"{specks} facet speck(s) ignored (< {args.island_area} mm^2, join within 0.6 mm)")

    big = [(z, p) for z, p in overh if p.area >= args.overhang_area]
    small = [(z, p) for z, p in overh if p.area < args.overhang_area]
    if big:
        summarise(rep, args, f"OVERHANGS past {args.angle:.0f} deg", "FAIL", big)
    if small:
        summarise(rep, args, f"minor overhang droop (< {args.overhang_area} mm^2/layer)", "WARN", small)
    summarise(rep, args, f"LEDGES (step <= {args.ledge} mm deep, e.g. mortar grooves; prints fine)", "INFO", ledges)
    summarise(rep, args, f"BRIDGES (<= {args.bridge:.0f} mm, fine on a tuned printer)", "INFO", bridges)
    # thin walls that persist matter; 1-2 layer slivers are surface transitions
    feats = cluster(thin)
    keep = [(z, p) for z, p in thin if any(f["n"] > 2 and f["z0"] <= z <= f["z1"] and
            math.hypot(f["x"]-p.centroid.x, f["y"]-p.centroid.y) < 8 for f in feats)]
    summarise(rep, args, f"THIN (< {args.min_wall} mm wide, 3+ layers)", "WARN", keep)
    if len(thin) - len(keep):
        rep.add("INFO", f"{len(thin)-len(keep)} one/two-layer thin sliver(s) at surface transitions ignored")

def section(m, z):
    g = to_geom(m.section_multiplane(plane_origin=[0, 0, 0], plane_normal=[0, 0, 1], heights=[z])[0])
    print(f"\n--- {m.metadata['name']} section at z={z}")
    if g.is_empty:
        print("  (nothing)"); return
    for i, p in enumerate(parts(g)):
        b = p.bounds
        print(f"  region {i}: outer {b[2]-b[0]:.2f} x {b[3]-b[1]:.2f} mm, "
              f"x[{b[0]:.2f},{b[2]:.2f}] y[{b[1]:.2f},{b[3]:.2f}], area {p.area:.1f}")
        for h in p.interiors:
            hb = Polygon(h).bounds
            print(f"     hole {hb[2]-hb[0]:.2f} x {hb[3]-hb[1]:.2f} mm at "
                  f"({(hb[0]+hb[2])/2:.2f}, {(hb[1]+hb[3])/2:.2f})")

def overlaps(meshes, rep, args):
    import manifold3d as mf
    def to_mf(m):
        return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32),
                                   tri_verts=np.asarray(m.faces, np.uint32)))
    mfs = [to_mf(m) for m in meshes]
    bad = 0
    for i in range(len(meshes)):
        for j in range(i + 1, len(meshes)):
            v = (mfs[i] ^ mfs[j]).volume()
            if v > args.overlap:
                bad += 1
                rep.add("FAIL", f"{meshes[i].metadata['name']} and {meshes[j].metadata['name']} overlap "
                                f"by {v:.2f} mm^3 (parts of one object must not overlap)")
    if not bad:
        rep.add("INFO", f"no overlaps between {len(meshes)} parts")

def gaps(meshes, args):
    """Smallest clearance between each pair of parts, layer by layer. Use on
    mating parts shown assembled: the number should match the fit you designed."""
    lh = args.layer
    zmin = min(m.bounds[0][2] for m in meshes); zmax = max(m.bounds[1][2] for m in meshes)
    hs = np.arange(zmin + lh / 2, zmax, lh)
    sl = [[to_geom(x) for x in m.section_multiplane(plane_origin=[0, 0, 0], plane_normal=[0, 0, 1],
                                                    heights=list(hs))] for m in meshes]
    print("\n--- clearances (smallest gap between parts, per pair)")
    for i in range(len(meshes)):
        for j in range(i + 1, len(meshes)):
            best = None
            for k, z in enumerate(hs):
                a, b = sl[i][k], sl[j][k]
                if a.is_empty or b.is_empty:
                    continue
                d = a.distance(b)
                if d < args.gap_max and (best is None or d < best[0]):
                    from shapely.ops import nearest_points
                    pa, pb = nearest_points(a, b)
                    best = (d, z, pa)
            n1, n2 = meshes[i].metadata["name"], meshes[j].metadata["name"]
            if best is None:
                print(f"  {n1} / {n2}: farther than {args.gap_max} mm everywhere")
            elif best[0] < 1e-3:
                print(f"  {n1} / {n2}: TOUCHING (first at z {best[1]:.1f}, ({best[2].x:.1f}, {best[2].y:.1f}))")
            else:
                print(f"  {n1} / {n2}: min gap {best[0]:.2f} mm at z {best[1]:.1f}, ({best[2].x:.1f}, {best[2].y:.1f})")

# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stl", nargs="+")
    ap.add_argument("--layer", type=float, default=0.2)
    ap.add_argument("--angle", type=float, default=45.0, help="max overhang from vertical")
    ap.add_argument("--tol", type=float, default=0.08, help="lateral slack mm for facet noise")
    ap.add_argument("--bridge", type=float, default=12.0, help="max bridge span mm")
    ap.add_argument("--ledge", type=float, default=1.0, help="horizontal step depth (mm) treated as harmless")
    ap.add_argument("--min-wall", type=float, default=0.8, help="thinnest wall (2 x 0.4 lines)")
    ap.add_argument("--min-area", type=float, default=0.3, help="ignore findings below this mm^2/layer")
    ap.add_argument("--overhang-area", type=float, default=4.0, help="overhang mm^2/layer that FAILs")
    ap.add_argument("--island-area", type=float, default=2.0, help="island mm^2 that FAILs")
    ap.add_argument("--overlap", type=float, default=1.0, help="allowed overlap mm^3 between parts")
    ap.add_argument("--max-list", type=int, default=8)
    ap.add_argument("--assembly", action="store_true", help="parts share one origin; check union as one print")
    ap.add_argument("--separate", action="store_true", help="with --assembly, also check each part alone")
    ap.add_argument("--allow-multibody", action="store_true")
    ap.add_argument("--gaps", action="store_true", help="report min clearance between each pair of parts")
    ap.add_argument("--gap-max", type=float, default=5.0)
    ap.add_argument("--section", type=float, action="append", default=[])
    ap.add_argument("--bed", type=float, nargs=3)
    args = ap.parse_args()
    global BED
    if args.bed:
        BED = tuple(args.bed)
    meshes = [load(p) for p in args.stl]

    if args.gaps:
        gaps(meshes, args)
        return
    if args.section:
        for m in meshes:
            for z in args.section:
                section(m, z)
        return

    results = []
    for m in meshes:
        rep = Report(m.metadata["name"])
        health(m, rep, args, on_bed=not args.assembly)
        if not args.assembly or args.separate:
            mm = m
            if args.assembly:   # printed alone: drop it to the bed
                mm = m.copy(); mm.apply_translation([0, 0, -m.bounds[0][2]])
            layer_checks([mm], rep, args)
        results.append(rep.show())
    if args.assembly and len(meshes) > 1:
        rep = Report("ASSEMBLY as one print (" + ", ".join(m.metadata["name"] for m in meshes) + ")")
        overlaps(meshes, rep, args)
        zmin = min(m.bounds[0][2] for m in meshes)
        if abs(zmin) > 0.01:
            rep.add("WARN", f"assembly lowest point z={zmin:.2f}, not on the bed")
        ext = np.max([m.bounds[1] for m in meshes], 0) - np.min([m.bounds[0] for m in meshes], 0)
        rep.add("INFO", f"assembly size {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} mm")
        if any(ext[i] > BED[i] for i in range(3)):
            rep.add("FAIL", "assembly does not fit the bed")
        layer_checks(meshes, rep, args)
        results.append(rep.show())
    print("\nOVERALL:", "FAIL" if "FAIL" in results else ("WARN" if "WARN" in results else "PASS"))
    sys.exit(1 if "FAIL" in results else 0)

if __name__ == "__main__":
    main()
