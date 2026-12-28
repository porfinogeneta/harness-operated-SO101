# pick-cube constraints

Only what is specific to this skill; general entries are in `constraints/soft.md`. Format: `learn/understand-environment.md`.

- [guideline] Square the jaws to the cube faces with rotate_gripper before grasping. A grasp has succeeded when the jaws stop near 10 and the cube is still held on a second look; a reading near 0 with the cube off the table slides out.
      source: 20261227-191652-pick-red-cube · date: 2026-12-27 · confidence: med
- [guideline] Keep the jaw axis level (within ~10 deg) as well as square to the cube: compute it from the pose (first column of the rotation matrix, z component) before descending. Matching yaw by wrist roll alone tilted it 19 deg and two grasps closed empty.
      source: 20261227-193635-pick-red-cube · date: 2026-12-27 · confidence: med
- [guideline] With the gripper about 53 deg below horizontal, move 0.8 cm beyond locate_cube.py's grasp point along the gripper's horizontal pointing direction and use ee z 0.019. Without it the jaws held only the near edge and the cube slipped out after the lift.
      source: 20261227-193635-pick-red-cube · date: 2026-12-27 · confidence: low
- [observation] Supersedes the numbers above where they differ: successful grasps stopped between about 10 and 13.5, at ee z 0.015-0.019.
      source: 20261227-193635-pick-red-cube, 20261227-193758-pick-red-cube, 20261227-194449-pick-red-cube · date: 2026-12-28 · confidence: med
