#!/usr/bin/env python3
"""Warp so101-sim camera frames onto a horizontal plane to get a top-down map with a grid.

Sends no motion commands. Camera models come from skills/pick-cube/scripts/locate_cube.py.
Inputs:  --pose x y z wx wy wz (for the wrist frame), --z plane height, --out png,
         --left/--right/--wrist image paths (any subset).
Output:  one panel per camera, x (forward) up, y (robot left) left, grid every 5 cm.
Note: anything higher than --z appears shifted away from the camera that saw it.
Example: topdown.py --z 0.01 --left L.jpg --right R.jpg --out map.png
Tested on the frames of step 000 of run *-sort-socks-pairs.
"""
import argparse, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy.spatial.transform import Rotation as R
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "skills/pick-cube/scripts"))
from locate_cube import CAMS, project

X = (0.00, 0.45); Y = (-0.35, 0.35); S = 1000  # px per metre


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pose", nargs=6, type=float)
    ap.add_argument("--z", type=float, default=0.01)
    ap.add_argument("--out", required=True)
    for c in CAMS:
        ap.add_argument("--" + c)
    a = ap.parse_args()
    h, w = int((X[1] - X[0]) * S), int((Y[1] - Y[0]) * S)
    xs = X[1] - (np.arange(h) + .5) / S
    ys = Y[1] - (np.arange(w) + .5) / S
    gx, gy = np.meshgrid(xs, ys, indexing="ij")
    pts = np.c_[gx.ravel(), gy.ravel(), np.full(gx.size, a.z)]
    panels = []
    for name in CAMS:
        path = getattr(a, name)
        if not path:
            continue
        p = np.array(CAMS[name])
        q = pts
        if name == "wrist":
            q = R.from_rotvec(a.pose[3:]).inv().apply(pts - np.array(a.pose[:3]))
        uv = project(p, q)
        depth = (R.from_rotvec(p[:3]).apply(q) + p[3:6])[:, 2]
        im = np.array(Image.open(path).convert("RGB"))
        u, v = np.round(uv).astype(int).T
        ok = (depth > 0.01) & (u >= 0) & (u < 640) & (v >= 0) & (v < 480)
        out = np.full((h * w, 3), 190, np.uint8)
        out[ok] = im[v[ok], u[ok]]
        img = Image.fromarray(out.reshape(h, w, 3))
        d = ImageDraw.Draw(img)
        for x in np.arange(0.05, 0.45, 0.05):
            row = (X[1] - x) * S
            d.line([(0, row), (w, row)], fill=(150, 200, 150))
            d.text((2, row - 11), f"x{x*100:.0f}", fill=(0, 100, 0))
        for y in np.arange(-0.30, 0.31, 0.05):
            col = (Y[1] - y) * S
            d.line([(col, 0), (col, h)], fill=(150, 200, 150))
            d.text((col + 1, h - 11), f"{y*100:.0f}", fill=(0, 100, 0))
        d.text((5, 5), name, fill=(0, 0, 0))
        panels.append(img)
    sheet = Image.new("RGB", (w * len(panels) + 10 * (len(panels) - 1), h), (0, 0, 0))
    for i, im in enumerate(panels):
        sheet.paste(im, (i * (w + 10), 0))
    sheet.save(a.out)


if __name__ == "__main__":
    main()
