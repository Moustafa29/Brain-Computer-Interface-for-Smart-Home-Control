"""Replay a recorded fan run through fan controller v1 and v2 (session/PROTOCOL.md J).

fan.csv holds the raw eSense attention and meditation behind every controller update,
so any controller version can be run again on the same input, with the smoothing,
dead zone and PWM steps of the session kit's FanController.

This was used on P03's run to see why v1 sat at PWM 255 and what v2 would have done.
v2 was written after seeing that run, so this replay is the reason for v2, not evidence
for it; P01's fan run is the test (PROTOCOL.md J).

usage (from the repository root):
  python evaluation/revision/scripts/fan_v2_replay.py <fan run folder> [--out replay.md]
"""
import argparse
import sys
from collections import deque
from pathlib import Path

import numpy as np
import pandas as pd

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "mind_state_control"))
import fuzzy_logic_att as v2          # noqa: E402
import fuzzy_logic_att_v1 as v1       # noqa: E402

PWM_MIN, PWM_MAX, PWM_START, STEP, DEADZONE = 100, 255, 140, 5, 0.10


def replay(system, fan: pd.DataFrame, cues: pd.DataFrame) -> pd.DataFrame:
    att, med, pwm, rows = deque(maxlen=15), deque(maxlen=15), PWM_START, []
    for _, r in fan.iterrows():
        att.append(r.attention)
        med.append(r.meditation)
        net = float(system.calculate_effects(np.mean(att), np.mean(med))["net_effect"])
        if abs(net) >= DEADZONE:
            step = max(1, int(round(STEP * min(1.0, abs(net)))))
            pwm = min(PWM_MAX, pwm + step) if net > 0 else max(PWM_MIN, pwm - step)
        rows.append((r.t, net, pwm))
    df = pd.DataFrame(rows, columns=["t", "net", "pwm"])
    out = []
    for _, c in cues.iterrows():
        on, pre = df[(df.t >= c.t_onset) & (df.t <= c.t_offset)], df[df.t < c.t_onset]
        p0 = int(pre.pwm.iloc[-1]) if len(pre) else int(on.pwm.iloc[0])
        out.append({"block": int(c.trial), "cue": c.cue, "net": on.net.mean(), "pwm_start": p0,
                    "pwm_end": int(on.pwm.iloc[-1])})
    return pd.DataFrame(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--out")
    a = ap.parse_args()
    d = Path(a.run)
    fan, cues = pd.read_csv(d / "fan.csv"), pd.read_csv(d / "cues.csv")
    r1 = replay(v1.MindStateControlSystem(), fan, cues)
    r2 = replay(v2.MindStateControlSystem(), fan, cues)
    md = [f"# Fan controller replay: {d.name}", "",
          "Same recorded eSense input, two controller versions (PROTOCOL.md J). v2 was written after "
          "seeing this run, so this table is the reason for v2, not evidence for it.", "",
          "| block | cue | v1 net effect | v1 PWM | v2 net effect | v2 PWM |", "|---|---|---|---|---|---|"]
    for (_, x), (_, y) in zip(r1.iterrows(), r2.iterrows()):
        md.append(f"| {x.block} | {x.cue} | {x.net:+.2f} | {x.pwm_start} -> {x.pwm_end} | "
                  f"{y.net:+.2f} | {y.pwm_start} -> {y.pwm_end} |")
    live = fan.pwm.iloc[-1]
    md += ["", f"Check: the v1 replay ends at PWM {r1.pwm_end.iloc[-1]}; the live run logged {live}."]
    text = "\n".join(md) + "\n"
    if a.out:
        Path(a.out).write_text(text)
    print(text)


if __name__ == "__main__":
    main()
