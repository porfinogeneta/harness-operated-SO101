# Soft constraints (guidelines and observations)

Format and rules: `learn/understand-environment.md`. Human entries override harness entries.

## Settings
- staleness window for skills: 14 days
- promotion threshold N: 3 successful runs

## Entries
<!-- - [observation|guideline|avoid] statement
       source: <run ID | human> · date: YYYY-MM-DD · confidence: low|med|high -->
- [observation] A single wrist image does not give depth: the cube looked centred between the jaws while it was several cm beyond them. Check the gripper-to-cube relation in the side views too, or compare wrist views from two poses.
      source: 20261227-191150-pick-red-cube · date: 2026-12-27 · confidence: high
- [observation] The arm's shadow is cast straight down, so it shows where the gripper is over the table.
      source: 20261227-191150-pick-red-cube · date: 2026-12-27 · confidence: med
- [observation] Near radius 0.15-0.17 m from the base at z below 0.07, moves are reported as blocked and the gripper pitch changes.
      source: 20261227-191150-pick-red-cube · date: 2026-12-27 · confidence: med
- [avoid] Do not close or reopen the jaws low beside the cube without re-locating it afterwards; contact can move it by several cm.
      source: 20261227-191150-pick-red-cube · date: 2026-12-27 · confidence: high
- [observation] At the default wrist roll the jaws open and close along robot x (fore-aft), not left-right. The fixed jaw is on the base side.
      source: 20261227-191652-pick-red-cube · date: 2026-12-27 · confidence: high
- [observation] The jaws meet about 0.6 cm behind and 1.1 cm right of the reported ee point (gripper frame 0.0056, -0.0104, -0.004). Put the fixed jaw outside the cube face, not the ee point on the cube centre.
      source: 20261227-191652-pick-red-cube · date: 2026-12-27 · confidence: high
- [observation] The harness saves each returned camera image to a file under its tool-results folder, so frames can be copied into runs/.
      source: 20261227-191652-pick-red-cube · date: 2026-12-27 · confidence: high
- [observation] The gripper reading can stay near 13 with empty jaws: at the start of this run it read 13.2 while the cube, held at the end of the previous run, was on the table. Verify holding from the images.
      source: 20261227-193758-pick-red-cube · date: 2026-12-27 · confidence: med
- [observation] The gripper points about 52 deg down, so level jaws are only possible roughly sideways to the arm; for some cube yaws, trade squareness against tilt (7.6 deg off the face with 9 deg tilt worked).
      source: 20261227-194449-pick-red-cube · date: 2026-12-27 · confidence: low
- [observation] The sim object is now a red sock, not the 4 cm cube; entries that name the cube were observed with the cube and are untested on the sock. Affects skill pick-cube.
      source: human (asked for a check against server code) · date: 2026-12-28 · confidence: high
- [observation] Scene: a white table, the arm and one red sock (soft two-layer deformable tube, about 20 x 7 cm, lying flat and loosely bent in an L: open cuff at one end, toe at the other). No bins or other objects. A server still describing another object is running old code.
      source: human (asked for a check against server code) · date: 2026-12-28 · confidence: high
- [observation] The sock is bent at random and dropped 16-28 cm from the base, within 60 deg of straight ahead, then settles for 2 s. This happens on the first tool call or live-view open after the server starts. No tool resets it (move_position HOME does not); only a server restart does.
      source: human (asked for a check against server code) · date: 2026-12-28 · confidence: high
