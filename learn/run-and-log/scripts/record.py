#!/usr/bin/env python3
"""Append a tool call to a run's steps.jsonl and copy camera images into its frames/.

  record.py <run-folder> step '<json object>' [camera=image ...]
  record.py <run-folder> final camera=image [camera=image ...]

"step" adds the "step", "t" and "frames" keys itself. Only handles files; sends nothing to the robot.
"""
import json
import shutil
import sys
import time
from pathlib import Path

CAMERAS = ("side_left", "side_right", "wrist")


def parse_images(pairs):
    images = []
    for pair in pairs:
        camera, _, path = pair.partition("=")
        if camera not in CAMERAS:
            sys.exit(f"error: unknown camera in {pair!r}; use one of {', '.join(CAMERAS)} as camera=path")
        if not Path(path).is_file():
            sys.exit(f"error: no image file at {path!r}; pass the path the harness saved it to")
        images.append((camera, Path(path)))
    return images


def copy(run, images, prefix):
    (run / "frames").mkdir(exist_ok=True)
    names = []
    for camera, source in images:
        name = f"frames/{prefix}-{camera}{source.suffix.lower() or '.jpg'}"
        shutil.copyfile(source, run / name)
        names.append(name)
    return names


def main(argv):
    if len(argv) < 3 or argv[1] not in ("step", "final"):
        sys.exit("error: usage: record.py <run-folder> step '<json>' [camera=image ...] "
                 "| final camera=image ...")
    run, command, rest = Path(argv[0]), argv[1], argv[2:]
    if not run.is_dir():
        sys.exit(f"error: no run folder at {str(run)!r}; create it first")
    if command == "final":
        print("\n".join(copy(run, parse_images(rest), "final")))
        return
    try:
        entry = json.loads(rest[0])
        assert isinstance(entry, dict)
    except (ValueError, AssertionError):
        sys.exit("error: the step must be one JSON object, quoted as a single argument")
    images = parse_images(rest[1:])
    log = run / "steps.jsonl"
    number = len(log.read_text(encoding="utf-8").splitlines()) + 1 if log.exists() else 1
    frames = copy(run, images, f"step-{number:03d}") if images else []
    line = {"step": number, "t": time.strftime("%H:%M:%S"), **entry, "frames": frames}
    with log.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(line, ensure_ascii=False) + "\n")
    print(f"step {number}")


if __name__ == "__main__":
    main(sys.argv[1:])
