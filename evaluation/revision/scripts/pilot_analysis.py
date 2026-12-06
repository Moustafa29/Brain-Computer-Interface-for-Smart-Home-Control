"""Pilot analysis behind the final system's 2.5 s double-blink window (PROTOCOL.md G, paper Section 6.6).

1. Why double blinks failed in the pilot (1.0 s window): every double-blink cue classified
   from the headset's raw blink packets.
2. What-if: the pilot's blink packets replayed with longer double-blink windows, scored by
   the session scorer.
3. Of the intended double blinks that the rule (2.5 s window) would call single, how many had
   any second blink in the headset's output within the window (the information a model would need).

usage: python pilot_analysis.py <pilot_sessions_dir> --out <report.md>
"""
import argparse, glob, os, sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "session"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze_session as A  # noqa: E402
import cue_model as C        # noqa: E402


def blinks(d):
    pk = pd.read_csv(f"{d}/packets.csv")
    return pk, pk[pk.blinkStrength.notna()][["t", "blinkStrength"]].to_numpy()


def classify(r):
    if r.n == 0 or not r.first_in: return "no blink in the trial window"
    if r.n == 1: return "only one blink"
    if r.s1 < 60: return "first blink below 60"
    if r.s2 < 60 and r.gap <= 1.0: return "second blink below 60, within 1 s"
    if r.s2 >= 60 and r.gap > 1.0: return "second blink 60 or more, later than 1 s"
    if r.s2 < 60 and r.gap > 1.0: return "second blink below 60 and later than 1 s"
    return "two blinks of 60 or more within 1 s (correct)"


def sim(bl, W, T1=60, T2=60):
    acts, pend = [], None
    for t, s in bl:
        if pend is not None and t - pend > W:
            acts.append({"t_blink": pend, "kind": "single"}); pend = None
        if pend is not None and s >= T2:
            acts.append({"t_blink": pend, "kind": "double"}); pend = None; continue
        if s >= T1:
            pend = t
    if pend is not None:
        acts.append({"t_blink": pend, "kind": "single"})
    return acts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pilot"); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    runs = sorted(d for d in glob.glob(os.path.join(a.pilot, "P01_*")) if os.path.isdir(d))
    md = ["# Pilot analysis (P01, 1.0 s window, original firmware)", "", f"Runs: {len(runs)}", ""]

    # 1. failure classes
    rows = []
    for d in runs:
        cues = pd.read_csv(f"{d}/cues.csv"); _, bl = blinks(d)
        for _, c in cues[cues.cue.isin(["WINDOW", "DOUBLE"])].iterrows():
            lo, hi = c.t_onset + 0.1, c.t_offset + 1.0
            b = bl[(bl[:, 0] >= lo) & (bl[:, 0] <= hi + 2.0)]
            rows.append(dict(n=len(b), first_in=bool(len(b) and b[0, 0] <= hi),
                             s1=b[0, 1] if len(b) else np.nan, s2=b[1, 1] if len(b) > 1 else np.nan,
                             gap=b[1, 0] - b[0, 0] if len(b) > 1 else np.nan))
    df = pd.DataFrame(rows); df["class"] = df.apply(classify, axis=1)
    md += [f"## 1. Double-blink cues by what the headset reported ({len(df)} cues)", "", "| what happened | cues |", "|---|---|"]
    md += [f"| {k} | {v} |" for k, v in df["class"].value_counts().items()]
    strong = df[(df.n > 1) & (df.s2 >= 60)].gap
    h = np.histogram(strong, bins=[0, .5, 1, 1.5, 2, 2.5, 3, 5])[0]
    md += ["", "Gap to a second blink of 60 or more (s): " +
           ", ".join(f"{lo}-{hi}: {n}" for lo, hi, n in zip([0, .5, 1, 1.5, 2, 2.5, 3], [.5, 1, 1.5, 2, 2.5, 3, 5], h)), ""]

    # 2. window what-if
    data = []
    for d in runs:
        cues = pd.read_csv(f"{d}/cues.csv"); _, bl = blinks(d)
        data.append((cues, bl, (cues.t_offset.max() - cues.t_fixation.min()) / 60))
    md += ["## 2. Pilot replayed with longer double-blink windows (detection and task runs pooled)", "",
           "| window | single cues | double cues | REST false | facial false | unprompted / min | all trials |",
           "|---|---|---|---|---|---|---|"]
    for W in (1.0, 1.5, 2.0, 2.5, 3.0):
        dfs, un, mins = [], 0, 0.0
        for cues, bl, dur in data:
            s_, u, _ = A.score(cues, sim(bl, W), dur); dfs.append(s_); un += u; mins += dur
        m = A.summarise(pd.concat(dfs), un, un / mins)
        f = lambda k: f"{m[k][0]}/{m[k][1]}"
        md.append(f"| {W:.1f} s | {f('single_hit')} | {f('double_hit')} | {f('rest_false_activation')} | "
                  f"{f('confounder_false_activation')} | {m['unprompted_per_min']:.2f} | {f('trial_accuracy')} |")
    md.append("")

    # 3. information available to a model
    X, E, y, info = C.dataset([d for d in runs])
    dbl = y == C.CLASSES.index("double")
    no_second = float(np.mean(E[dbl, 1] == 0)) if dbl.any() else float("nan")
    md += ["## 3. Episodes the rule (2.5 s window) would call single", "",
           f"{len(y)} episodes; cue says none {int((y == 0).sum())}, single {int((y == 1).sum())}, double {int(dbl.sum())}.",
           f"Of the {int(dbl.sum())} intended double blinks among them, {100 * no_second:.0f}% have no second blink "
           f"of any strength within the window in the headset's output.", ""]
    Path(a.out).write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
