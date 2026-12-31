#!/usr/bin/env python3
"""Find the camera of a photo from known points, then draw the model over the photo.

  match_camera.py photo.jpg points.csv --mesh part.stl neighbor.stl --out overlay.png

points.csv has a header and one row per point:
  name,x,y,z,u,v,use
  x,y,z   place in the model's axes, in mm
  u,v     place in the photo, in pixels from the top left (after any phone rotation)
  use     "fit" to solve with it, "check" to leave it out and test the answer with it

Use at least 6 "fit" points that are spread out in depth, plus 2 or more "check"
points. Never use points from the part you are checking.

Lines behind other surfaces are drawn too, so expect a few that the photo can't show.

Works on whole photos. For a cropped one add --free-center, which needs more points.
"""
import argparse, csv, itertools, sys
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation


def project(p, X):
    """p = rotation vector, camera position, log focal length, image center u, v."""
    c = (np.asarray(X, float) - p[3:6]) @ Rotation.from_rotvec(p[:3]).as_matrix().T
    z = np.where(np.abs(c[:, 2]) < 1e-6, 1e-6, c[:, 2])
    f = np.exp(p[6])
    return np.c_[p[7] + f * c[:, 0] / z, p[8] + f * c[:, 1] / z], c[:, 2]


def solve(X, U, size, free_center=False):
    """Every distinct camera that explains the points, best first: [(rms px, p)]."""
    w, h = size
    mid, spread = X.mean(0), np.linalg.norm(X - X.mean(0), axis=1).max()
    px = max(np.linalg.norm(U - U.mean(0), axis=1).max(), 1)
    n = 7 if not free_center else 9
    found = []
    dirs = [np.array(d, float) for d in itertools.product((-1, 0, 1), repeat=3) if any(d)]
    for d, roll in itertools.product(dirs, range(4)):
        f = 0.9 * max(w, h)
        d = d / np.linalg.norm(d)
        pos = mid + d * f * spread / px
        side = np.cross(-d, [0, 0, 1.0] if abs(d[2]) < 0.9 else [0, 1.0, 0])
        side /= np.linalg.norm(side)
        R = np.stack([side, np.cross(-d, side), -d])
        R = Rotation.from_euler("z", 90 * roll, degrees=True).as_matrix() @ R
        full = np.r_[Rotation.from_matrix(R).as_rotvec(), pos, np.log(f), w / 2, h / 2]

        def res(q):
            p = np.r_[q, full[n:]]
            uv, z = project(p, X)
            return np.r_[((uv - U) / 3).ravel(), 0.01 * np.minimum(z, 0),
                         (p[6] - np.log(f)) / 2, (p[7:9] - [w / 2, h / 2]) / (0.1 * max(w, h))]
        scale = np.r_[[0.1] * 3, [spread] * 3, 0.1, [50] * (n - 7)]
        try:
            s = least_squares(res, full[:n], x_scale=scale, max_nfev=200)
        except ValueError:
            continue
        p = np.r_[s.x, full[n:]]
        uv, z = project(p, X)
        if (z <= 0).any():
            continue
        rms = float(np.sqrt(((uv - U) ** 2).sum(1).mean()))
        if not any(np.linalg.norm(p[3:6] - q[3:6]) < 0.05 * np.linalg.norm(p[3:6] - mid)
                   for r, q in found if r <= rms + 0.01):
            found.append((rms, p))
    found.sort(key=lambda t: t[0])
    return found


def lines(mesh, p, angle):
    """Outline and sharp edges of a mesh as seen by the camera."""
    n, c = mesh.face_normals, mesh.triangles_center
    front = ((p[3:6] - c) * n).sum(1) > 0
    a = mesh.face_adjacency
    keep = (front[a[:, 0]] != front[a[:, 1]]) | \
           ((mesh.face_adjacency_angles > np.radians(angle)) & front[a].any(1))
    return mesh.vertices[mesh.face_adjacency_edges[keep]]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("photo"); ap.add_argument("points")
    ap.add_argument("--mesh", nargs="*", default=[], help="STL files in the same axes as the points")
    ap.add_argument("--out", default="overlay.png")
    ap.add_argument("--angle", type=float, default=30, help="draw edges sharper than this (degrees)")
    ap.add_argument("--free-center", action="store_true", help="for a cropped photo")
    a = ap.parse_args()
    import trimesh
    from PIL import Image, ImageDraw, ImageOps
    img = ImageOps.exif_transpose(Image.open(a.photo)).convert("RGB")
    rows = list(csv.DictReader(open(a.points, newline="")))
    X = np.array([[float(r[k]) for k in "xyz"] for r in rows])
    U = np.array([[float(r[k]) for k in "uv"] for r in rows])
    fit = np.array([(r.get("use") or "fit").strip() != "check" for r in rows])
    need = 7 if a.free_center else 6
    if fit.sum() < need:
        sys.exit(f"Need at least {need} fit points, got {fit.sum()}.")
    s = np.linalg.svd(X[fit] - X[fit].mean(0), compute_uv=False)
    if s[2] < 0.03 * s[0]:
        print("WARN: the fit points lie nearly in one plane. Add points nearer and farther away.")
    if fit.all():
        print('WARN: no "check" points, so nothing tests this camera.')
    cams = solve(X[fit], U[fit], img.size, a.free_center)
    if not cams:
        sys.exit("No camera found. Check the points for swapped numbers.")
    rms, p = cams[0]
    uv, z = project(p, X)
    e = np.linalg.norm(uv - U, axis=1)
    print(f"camera at {p[3:6].round(0).tolist()} mm, focal length {np.exp(p[6]):.0f} px, fit error {rms:.1f} px")
    for r, d, zz, f in zip(rows, e, z, fit):
        print(f"  {r['name'][:30]:30s} {'fit  ' if f else 'CHECK'} {d:6.1f} px  about {d * zz / np.exp(p[6]):6.1f} mm")
    for r2, q in cams[1:3]:
        if r2 < max(2 * rms, 3):
            print(f"WARN: a second camera at {q[3:6].round(0).tolist()} fits almost as well "
                  f"({r2:.1f} px). Add points before trusting either.")
    draw = ImageDraw.Draw(img)
    width = max(1, round(max(img.size) / 1200))
    colors = ["#00e5ff", "#ff3df2", "#ffe600", "#4dff4d", "#ff7a1a"]
    for i, path in enumerate(a.mesh):
        seg = lines(trimesh.load(path, force="mesh"), p, a.angle)
        if not len(seg):
            continue
        q, zz = project(p, seg.reshape(-1, 3))
        for (u0, v0), (u1, v1) in q.reshape(-1, 2, 2)[(zz.reshape(-1, 2) > 1).all(1)]:
            draw.line([(u0, v0), (u1, v1)], fill=colors[i % len(colors)], width=width)
    for (u, v), f in zip(U, fit):
        k = 5 * width
        draw.ellipse([u - k, v - k, u + k, v + k], outline="#ffffff" if f else "#ff0000", width=width)
    img.save(a.out)
    print(f"wrote {a.out}. White rings are fit points, red rings are check points.")


if __name__ == "__main__":
    main()
