#!/usr/bin/env python3
"""Locate the red 4 cm cube from the so101-sim camera frames and suggest a grasp pose.

Reads images only; sends no motion commands.

Inputs:  --pose x y z wx wy wz   gripper pose (metres, rotation vector) when the frames were taken
         side_left.jpg side_right.jpg wrist.jpg
Outputs: cube x, y (m), yaw (deg, mod 90), fit error (px), jaw-axis angle, and the ee x, y
         to descend at (z about 0.019, jaws 70), then close to 0.
Example: python3 skills/pick-cube/scripts/locate_cube.py --pose 0.1647 0.2195 0.0947 1.079 2.852 0.461 L.jpg R.jpg W.jpg

Camera models were fitted on 2026-12-27 (run 20261227-191652-pick-red-cube); refit if cameras move.
The grasp is only valid if the jaw axis is within a few degrees of a cube face normal
(use rotate_gripper, then run again). Do not trust a fit where the arm hides part of the cube.

Tested on that run's frames: before attempt 6 it gave cube (0.169, 0.199); the grasp there succeeded.
Needs numpy, scipy, Pillow.
"""
import argparse
import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation, binary_erosion
from scipy.optimize import least_squares
from scipy.spatial import ConvexHull
from scipy.spatial.transform import Rotation as R

# rotvec(3), translation(3), focal length (px); wrist is relative to the gripper frame
CAMS = {"left": [0.389052, 2.797964, -1.176335, 0.173266, -0.011291, 0.539310, 304.325864],
        "right": [2.246560, 0.138053, -0.037666, -0.172014, 0.013332, 0.519022, 304.317802],
        "wrist": [0.429591, -0.011872, -0.002237, 0.007467, 0.025696, 0.114581, 347.644560]}
CLOSE_POINT = np.array([0.0056, -0.0104, -0.004])  # where the jaws meet, gripper frame
FIXED_JAW_STANDOFF = 0.022  # cube centre to closing point, towards the fixed jaw


def project(p, pts):
    c = R.from_rotvec(p[:3]).apply(pts) + p[3:6]
    return p[6] * c[:, :2] / c[:, 2:] + [320, 240]


def contour(path):
    a = np.array(Image.open(path).convert("RGB")).astype(int)
    red = (a[..., 0] > 80) & (a[..., 1] < 60) & (a[..., 2] < 60)
    dark = binary_dilation((a.sum(2) < 120) & (a[..., 0] < 60), iterations=4)
    y, x = np.nonzero(red & ~binary_erosion(red) & ~dark)
    return np.c_[x, y][::3].astype(float)


def distance_to_hull(pts, uv):
    h = uv[ConvexHull(uv).vertices]
    ab = np.roll(h, -1, 0) - h
    t = np.clip(((pts[:, None] - h) * ab).sum(2) / (ab * ab).sum(1), 0, 1)
    return np.linalg.norm(pts[:, None] - (h + t[..., None] * ab), axis=2).min(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pose", nargs=6, type=float, required=True)
    ap.add_argument("images", nargs=3)
    args = ap.parse_args()
    ee, rot = np.array(args.pose[:3]), R.from_rotvec(args.pose[3:])
    contours = [contour(p) for p in args.images]
    corners = np.array([[i, j, k] for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]) * 0.02

    def residuals(v):
        pts = corners @ R.from_euler("z", v[2]).as_matrix().T + [v[0], v[1], 0.02]
        in_wrist = rot.inv().apply(pts - ee)
        uvs = [project(np.array(CAMS["left"]), pts), project(np.array(CAMS["right"]), pts),
               project(np.array(CAMS["wrist"]), in_wrist)]
        return np.concatenate([distance_to_hull(c, uv) for c, uv in zip(contours, uvs) if len(c)])

    fit = min((least_squares(residuals, [x, y, a], loss="soft_l1")
               for x, y in ((0.2, 0.1), (0.2, -0.1), (0.25, 0.0)) for a in (-0.6, 0.0, 0.6)),
              key=lambda s: s.cost)
    cube, yaw = fit.x[:2], np.degrees(fit.x[2]) % 90
    axis = rot.as_matrix()[:2, 0]
    axis = axis / np.linalg.norm(axis)  # points towards the fixed jaw
    target = cube + FIXED_JAW_STANDOFF * axis - rot.apply(CLOSE_POINT)[:2]
    print(f"cube x={cube[0]:.4f} y={cube[1]:.4f} yaw={yaw:.1f} deg, rms={np.sqrt(np.mean(fit.fun**2)):.1f} px")
    print(f"jaw axis={np.degrees(np.arctan2(axis[1], axis[0])) % 90:.1f} deg (mod 90)")
    print(f"grasp ee x={target[0]:.4f} y={target[1]:.4f}")


if __name__ == "__main__":
    main()
