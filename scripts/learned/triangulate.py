#!/usr/bin/env python3
"""3D point from pixels of the same feature in two or more so101-sim camera frames.

Sends no motion commands. Camera models from skills/pick-cube/scripts/locate_cube.py.
Each view is CAM:u,v (left/right) or wrist:u,v,x,y,z,wx,wy,wz (pose of that frame).
Output: x y z (m) and the rms distance of the rays from the point (m).
Example: triangulate.py wrist:203,207,.257,.144,.070,1.33,2.33,.85 wrist:238,200,.276,.138,.069,1.36,2.30,.82
Tested on wrist frames of run *-sort-socks-pairs.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation as R
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "skills/pick-cube/scripts"))
from locate_cube import CAMS


def ray(spec):
    cam, nums = spec.split(":")
    v = [float(n) for n in nums.split(",")]
    p = np.array(CAMS[cam])
    rc = R.from_rotvec(p[:3]).inv()
    o = -rc.apply(p[3:6])
    d = rc.apply([(v[0] - 320) / p[6], (v[1] - 240) / p[6], 1])
    if cam == "wrist":
        g = R.from_rotvec(v[5:8])
        o, d = g.apply(o) + v[2:5], g.apply(d)
    return o, d / np.linalg.norm(d)


rays = [ray(s) for s in sys.argv[1:]]
A = sum(np.eye(3) - np.outer(d, d) for _, d in rays)
x = np.linalg.solve(A, sum((np.eye(3) - np.outer(d, d)) @ o for o, d in rays))
res = [np.linalg.norm((np.eye(3) - np.outer(d, d)) @ (x - o)) for o, d in rays]
print("x %.4f y %.4f z %.4f" % tuple(x), "rms %.4f" % np.sqrt(np.mean(np.square(res))))
