"""Per-session counts before and after windowing (reviewer comment R1-3).

Rows are logged headset packets. Blink windows: 20 rows, step 3, start positions taken
across the whole file and windows spanning two sessions dropped (blink_control/session_cv.py).
State windows: 20 rows, step 2, within each session (evaluation/01_mindstate_session_cv.md).

usage: python r1_3_session_counts.py <repo_root> <results_dir>
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

root, out = Path(sys.argv[1]), Path(sys.argv[2])
df = pd.read_csv(root / "data/all_data_labeled_final6.csv")
state_ids = pd.read_csv(root / "evaluation/mind_state_session_ids.csv")
state_rows = state_ids.session_id.value_counts()

sid = df.session_id.to_numpy()
blink_w = {}
for s in range(0, len(sid) - 20 + 1, 3):
    if len(np.unique(sid[s:s + 20])) == 1:
        blink_w[sid[s]] = blink_w.get(sid[s], 0) + 1

rows = []
for s, g in df.groupby("session_id", sort=True):
    n_state = int(state_rows.get(s, 0))
    rows.append({
        "session_id": int(s),
        "corpus": "attention/relaxation and blink" if n_state else "blink only",
        "rows": len(g),
        "duration_s": round(float(g.time.max() - g.time.min()), 1),
        "rows_no_blink": int((g.blinkType == 0).sum()),
        "rows_single": int((g.blinkType == 1).sum()),
        "rows_double": int((g.blinkType == 2).sum()),
        "blink_windows": blink_w.get(s, 0),
        "state_rows": n_state,
        "state_windows": max(0, (n_state - 20) // 2 + 1) if n_state else 0,
        "note": "shorter than one 20-row window; no windows" if len(g) < 20 else "",
    })
t = pd.DataFrame(rows)
out.mkdir(parents=True, exist_ok=True)
t.to_csv(out / "r1_3_session_counts.csv", index=False)
tot = t[["rows", "rows_no_blink", "rows_single", "rows_double", "blink_windows", "state_rows", "state_windows"]].sum()
md = ["# Per-session counts (R1-3)", "",
      f"{len(t)} session ids; {int((t.state_rows > 0).sum())} hold attention/relaxation data, "
      f"{int((t.corpus == 'blink only').sum())} are blink-only recordings.", "",
      "| total | value |", "|---|---|"] + [f"| {k} | {int(v):,} |" for k, v in tot.items()] + [
      "", "Sessions without windows: " + ", ".join(f"{r.session_id} ({r.rows} rows)" for r in t.itertuples() if r.blink_windows == 0),
      "", "Per-session table: `r1_3_session_counts.csv`.", ""]
(out / "r1_3_session_counts.md").write_text("\n".join(md))
print("\n".join(md))
