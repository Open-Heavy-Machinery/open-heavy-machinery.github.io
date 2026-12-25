#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Render the two images of open-crane's page that its README does not have, offscreen (EGL).

  source <open-crane>/.venv/bin/activate         # open-crane's requirements.txt installed there: MuJoCo 3.17.0, pinned
  MUJOCO_GL=egl python tools/crane/render.py <open-crane checkout at v0.3.0> <out dir>

- boom60_sway.png: the peer's model (boom60.xml) stepped by open-crane's MjCrane, as in its test_cosim.py
  check 3: 15 t on 4 falls, luff 60 deg, boom 30 m, 20 m of hang; slewing 2 s at 0.12 rad/s, then stopped.
  The shot is taken at the largest swing across the boom in the 9 s after the stop.
- puppet.png: the puppet view, open-crank's crane posed on crane.xml from the trace open-crane's tests use
  (tests/data/movements_light.trace.csv.gz, open-crank v1.0.0), at pose 1500.

The page's JPEGs are these PNGs at 1280 px wide (Pillow, quality 85); the README's images are copied as they are
and converted the same way.
"""
import math
import os
import sys

root, out = sys.argv[1], sys.argv[2]
sys.path[:0] = [root, os.path.join(root, "tests")]
os.environ.setdefault("MUJOCO_GL", "egl")
import mujoco                                   # noqa: E402
from PIL import Image                           # noqa: E402
from ohm.mj_crane import MjCrane                # noqa: E402
from ohm.pose import Puppet                     # noqa: E402
from ohm.sources import TraceSource             # noqa: E402
from ohm.view import Session                    # noqa: E402
from test_cosim import fmax_hold                # noqa: E402

os.makedirs(out, exist_ok=True)


def shot(m, d, name, lookat, dist, az, el, w=1600, h=900):
    r = mujoco.Renderer(m, h, w)
    cam = mujoco.MjvCamera()
    cam.lookat[:], cam.distance, cam.azimuth, cam.elevation = lookat, dist, az, el
    r.update_scene(d, cam)
    Image.fromarray(r.render()).save(os.path.join(out, name))
    r.close()


def slew_stop(after):
    c = MjCrane()
    c.set_falls(4)
    c.set_hook_t(15)
    c.set_pose(4 * 20.0, 60, 30, 0)
    hold = fmax_hold(c.b)
    for _ in range(50):
        c.step((0, 0, 0, 0), hold)
    for _ in range(200):
        c.step((0, 0, 0, 0.12), hold)
    ys = []
    for _ in range(after):
        c.step((0, 0, 0, 0), hold)
        ys.append(abs(c.answer()[13]))      # the hook's offset across the boom
    return c, ys


_, ys = slew_stop(900)
k = max(range(len(ys)), key=ys.__getitem__)
c, ys = slew_stop(k + 1)
hook = c.d.xpos[mujoco.mj_name2id(c.m, mujoco.mjtObj.mjOBJ_BODY, "hook")]
head = c.d.xpos[mujoco.mj_name2id(c.m, mujoco.mjtObj.mjOBJ_BODY, "swing")]
mid = (hook + head) / 2 * 0.6
slew = math.degrees(c.d.qpos[c.qadr["slew"]])
shot(c.m, c.d, "boom60_sway.png", (mid[0], mid[1], 13), 46, slew + 28, -6)
print(f"boom60_sway.png: {k * 0.01:.2f} s after the stop, the hook {ys[-1]:.2f} m across the boom")

s = Session(TraceSource(os.path.join(root, "tests/data/movements_light.trace.csv.gz")), reeving=1,
            puppet=Puppet(key="work"))
m, d = s.model()
s.replay_all(lambda _i: s.poses == 1500 and shot(m, d, "puppet.png", (0, 0, 16), 72, 135, -10))
s.close()
print("puppet.png: pose 1500")
