"""Cue-trained CNN-BiLSTM for blink type (session/PROTOCOL.md, section H).

The repository's CNN-BiLSTM learned labels made by the headset's own threshold-and-
timing rule. Here the label is the cue the participant was shown, which does not come
from the headset. The model is trained on the pilot participant only and frozen; it is
then judged on participants recorded after the pilot.

Hybrid decision (what the model would deploy as):
  1. threshold rule: a blink of strength >= 60 opens an episode (the corrected gate at
     0.60 accepts exactly these);
  2. a second blink >= 60 within the double-blink window (2.5 s) -> double, at once,
     exactly as the rule;
  3. otherwise, when the window ends, the CNN-BiLSTM decides single / double / nothing
     from the episode (blink packets of any strength, band powers, eSense).
So the model only decides the episodes the rule would have called single.

usage:
  python cue_model.py train <pilot_sessions_dir> <model_out_dir>
  python cue_model.py eval  <model_dir> <session_dir> [<session_dir> ...] --out <report.md>
"""
import argparse, glob, hashlib, json, os, random, sys
from pathlib import Path

import numpy as np
import pandas as pd

WINDOW = 2.5             # double-blink window (s), PROTOCOL G
THRESH = 60              # rule threshold
PRE, STEP = 1.0, 0.1     # grid starts 1 s before the first blink, 0.1 s bins
N_STEPS = int(round((PRE + WINDOW) / STEP))
BANDS = ["delta", "theta", "lowAlpha", "highAlpha", "lowBeta", "highBeta", "lowGamma", "highGamma"]
CLASSES = ["none", "single", "double"]
KIND_OF = {"SINGLE": "single", "DOOR": "single", "DOUBLE": "double", "WINDOW": "double"}
SEED = 42

SESSION_DIR = Path(__file__).resolve().parents[3] / "session"
sys.path.insert(0, str(SESSION_DIR))


# ------------------------------------------------------------------ episodes
def load_run(d):
    d = Path(d)
    pk = pd.read_csv(d / "packets.csv")
    cues = pd.read_csv(d / "cues.csv")
    meta = json.loads((d / "meta.json").read_text())
    return pk, cues, meta


def episodes(pk):
    """Rule pass at WINDOW: list of dicts {t0, kind ('double' decided by rule | 'open'), t_second}."""
    bl = pk[pk.blinkStrength.notna()][["t", "blinkStrength"]].to_numpy()
    out, cur = [], None
    for t, s in bl:
        if cur is not None and t - cur["t0"] > WINDOW:
            out.append(cur); cur = None
        if cur is not None and s >= THRESH:
            cur.update(kind="double", t_second=t); out.append(cur); cur = None
            continue
        if cur is None and s >= THRESH:
            cur = {"t0": t, "kind": "open", "t_second": None}
    if cur is not None:
        out.append(cur)
    return out


def label_of(t0, cues):
    """Cue the blink belongs to (same window as the session report)."""
    hit = cues[(cues.t_onset + 0.10 <= t0) & (t0 <= cues.t_offset + 1.0)]
    if not len(hit):
        return "none"
    return KIND_OF.get(hit.cue.iloc[0], "none")


def features(pk, t0):
    """Sequence (N_STEPS x 11) and engineered features (8) for an episode starting at t0."""
    lo = t0 - PRE
    edges = lo + STEP * np.arange(N_STEPS + 1)
    bl = pk[pk.blinkStrength.notna()][["t", "blinkStrength"]].to_numpy()
    eeg = pk[pk[BANDS[0]].notna()]
    seq = np.zeros((N_STEPS, 1 + len(BANDS) + 2), dtype=np.float32)
    for i in range(N_STEPS):
        m = (bl[:, 0] >= edges[i]) & (bl[:, 0] < edges[i + 1])
        if m.any():
            seq[i, 0] = bl[m, 1].max() / 255.0
        prev = eeg[eeg.t <= edges[i + 1]]
        if len(prev):
            r = prev.iloc[-1]
            seq[i, 1:1 + len(BANDS)] = np.log10(r[BANDS].to_numpy(dtype=float) + 1.0)
            seq[i, -2] = (r.attention if pd.notna(r.attention) else 0) / 100.0
            seq[i, -1] = (r.meditation if pd.notna(r.meditation) else 0) / 100.0
    after = bl[(bl[:, 0] > t0) & (bl[:, 0] <= t0 + WINDOW)]
    first = bl[np.isclose(bl[:, 0], t0)][0, 1] if np.isclose(bl[:, 0], t0).any() else THRESH
    before = bl[(bl[:, 0] >= t0 - 3.0) & (bl[:, 0] < t0)]
    eng = np.array([
        first / 255.0,
        len(after),
        after[:, 1].max() / 255.0 if len(after) else 0.0,
        (after[0, 0] - t0) / WINDOW if len(after) else 1.0,
        after[0, 1] / 255.0 if len(after) else 0.0,
        len(before),
        before[:, 1].max() / 255.0 if len(before) else 0.0,
        (t0 - before[-1, 0]) / 3.0 if len(before) else 1.0,
    ], dtype=np.float32)
    return seq, eng


def dataset(run_dirs, with_labels=True):
    X, E, y, info = [], [], [], []
    for d in run_dirs:
        pk, cues, meta = load_run(d)
        for ep in episodes(pk):
            if ep["kind"] != "open":
                continue
            seq, eng = features(pk, ep["t0"])
            X.append(seq); E.append(eng)
            y.append(CLASSES.index(label_of(ep["t0"], cues)) if with_labels else -1)
            info.append((str(d), ep["t0"]))
    return np.stack(X), np.stack(E), np.array(y), info


# --------------------------------------------------------------------- model
def build(n_ch, n_eng):
    import tensorflow as tf
    from tensorflow.keras import layers, regularizers, Input, Model
    seq_in = Input(shape=(N_STEPS, n_ch), name="sequence")
    x = layers.Conv1D(16, 3, activation="relu", padding="same")(seq_in)
    x = layers.BatchNormalization()(x)
    x = layers.Conv1D(16, 3, activation="relu", padding="same")(x)
    x = layers.MaxPooling1D(2)(x)
    x = layers.Dropout(0.3)(x)
    x = layers.Bidirectional(layers.LSTM(16, dropout=0.3))(x)
    eng_in = Input(shape=(n_eng,), name="engineered")
    f = layers.Dense(16, activation="relu", kernel_regularizer=regularizers.l2(1e-3))(eng_in)
    z = layers.concatenate([x, f])
    z = layers.Dense(16, activation="relu", kernel_regularizer=regularizers.l2(1e-3))(z)
    z = layers.Dropout(0.3)(z)
    out = layers.Dense(3, activation="softmax")(z)
    m = Model([seq_in, eng_in], out)
    m.compile(optimizer=tf.keras.optimizers.Adam(1e-3), loss="sparse_categorical_crossentropy",
              metrics=["accuracy"])
    return m


def set_seed():
    import tensorflow as tf
    os.environ["PYTHONHASHSEED"] = str(SEED)
    random.seed(SEED); np.random.seed(SEED); tf.random.set_seed(SEED)
    try:
        tf.config.experimental.enable_op_determinism()
    except Exception:
        pass


def fit(X, E, y, epochs, prep=None):
    if prep is None:
        mu = X[:, :, 1:1 + len(BANDS)].reshape(-1, len(BANDS)).mean(0)
        sd = X[:, :, 1:1 + len(BANDS)].reshape(-1, len(BANDS)).std(0) + 1e-6
        prep = {"band_mean": mu.tolist(), "band_std": sd.tolist()}
    Xn = normalise(X, prep)
    counts = np.bincount(y, minlength=3).astype(float)
    cw = {k: (len(y) / (3 * counts[k])) if counts[k] else 0.0 for k in range(3)}
    set_seed()
    m = build(X.shape[2], E.shape[1])
    m.fit([Xn, E], y, epochs=epochs, batch_size=16, class_weight=cw, verbose=0, shuffle=True)
    return m, prep


def normalise(X, prep):
    Xn = X.copy()
    Xn[:, :, 1:1 + len(BANDS)] = (Xn[:, :, 1:1 + len(BANDS)] - np.array(prep["band_mean"])) / np.array(prep["band_std"])
    return Xn


# ------------------------------------------------------------------ decisions
def hybrid_actions(run_dir, model=None, prep=None, use_model=True):
    """Actions for the session scorer: [{'t_blink', 'kind'}]."""
    pk, cues, meta = load_run(run_dir)
    eps = episodes(pk)
    acts = []
    opens = [e for e in eps if e["kind"] == "open"]
    preds = {}
    if use_model and opens:
        X, E = zip(*[features(pk, e["t0"]) for e in opens])
        p = model.predict([normalise(np.stack(X), prep), np.stack(E)], verbose=0)
        preds = {e["t0"]: CLASSES[int(np.argmax(pi))] for e, pi in zip(opens, p)}
    for e in eps:
        if e["kind"] == "double":
            acts.append({"t_blink": e["t0"], "kind": "double"})
        elif not use_model:
            acts.append({"t_blink": e["t0"], "kind": "single"})
        elif preds[e["t0"]] != "none":
            acts.append({"t_blink": e["t0"], "kind": preds[e["t0"]]})
    return acts, cues


def evaluate(run_dirs, model, prep):
    import analyze_session as A
    rows = {}
    for name, use in (("rule + corrected gate 0.60, 2.5 s window", False),
                      ("hybrid: rule + cue-trained CNN-BiLSTM", True)):
        dfs, un, mins = [], 0, 0.0
        for d in run_dirs:
            acts, cues = hybrid_actions(d, model, prep, use)
            dur = (cues.t_offset.max() - cues.t_fixation.min()) / 60
            df, u, _ = A.score(cues, acts, dur)
            dfs.append(df); un += u; mins += dur
        df = pd.concat(dfs, ignore_index=True)
        rows[name] = (A.summarise(df, un, un / mins if mins else np.nan),
                      df.outcome.isin(["correct", "correct_reject"]).to_numpy())
    return rows


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


# ---------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("train"); t.add_argument("pilot"); t.add_argument("out")
    e = sub.add_parser("eval"); e.add_argument("model"); e.add_argument("sessions", nargs="+")
    e.add_argument("--out", required=True)
    a = ap.parse_args()
    os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")

    if a.cmd == "train":
        runs = sorted(d for d in glob.glob(os.path.join(a.pilot, "P01_*")) if os.path.isdir(d))
        runs = [d for d in runs if json.loads(Path(d, "meta.json").read_text())["block"] in ("detection", "task")]
        X, E, y, info = dataset(runs)
        print(f"{len(runs)} pilot runs, {len(y)} episodes the rule calls single; labels:",
              dict(zip(CLASSES, np.bincount(y, minlength=3).tolist())))
        # leave-one-run-out on the pilot to choose the number of epochs
        run_of = np.array([runs.index(i[0]) for i in info])
        grid, cv = (20, 40, 80), {}
        for ep in grid:
            hits = []
            for r in range(len(runs)):
                tr, te = run_of != r, run_of == r
                if te.sum() == 0:
                    continue
                m, prep = fit(X[tr], E[tr], y[tr], ep)
                p = m.predict([normalise(X[te], prep), E[te]], verbose=0).argmax(1)
                hits.append((p == y[te]).sum())
            cv[ep] = int(np.sum(hits)) / len(y)
            print(f"  epochs {ep}: leave-one-run-out episode accuracy {cv[ep]:.3f}")
        best = max(grid, key=lambda k: (cv[k], -k))
        m, prep = fit(X, E, y, best)
        out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
        m.save(out / "cue_model.keras")
        meta = {"trained_on": [Path(r).name for r in runs], "episodes": int(len(y)),
                "label_counts": dict(zip(CLASSES, np.bincount(y, minlength=3).tolist())),
                "epochs": best, "cv_episode_accuracy": cv, "window_s": WINDOW, "threshold": THRESH,
                "grid_pre_s": PRE, "grid_step_s": STEP, "seed": SEED, **prep}
        (out / "cue_model.json").write_text(json.dumps(meta, indent=2))
        (out / "SHA256SUMS").write_text("".join(f"{sha(out / f)}  {f}\n" for f in ("cue_model.keras", "cue_model.json")))
        # pilot itself (training data: optimistic, for reference only)
        res = evaluate(runs, m, prep)
        for k, (s, _) in res.items():
            print(f"  pilot (training data) {k}: single {s['single_hit']}, double {s['double_hit']}, "
                  f"all {s['trial_accuracy']}")
        print("frozen to", out)

    else:
        import tensorflow as tf
        import analyze_session as A
        m = tf.keras.models.load_model(Path(a.model) / "cue_model.keras")
        prep = json.loads((Path(a.model) / "cue_model.json").read_text())
        dirs = []
        for p in a.sessions:
            dirs += sorted(d for d in glob.glob(p) if os.path.isdir(d))
        dirs = [d for d in dirs if json.loads(Path(d, "meta.json").read_text())["block"] in ("detection", "task")]
        res = evaluate(dirs, m, prep)
        (rule, ok_r), (hyb, ok_h) = res.values()
        n01, n10, p = A.mcnemar(ok_r, ok_h)
        fmt = lambda t: f"{t[0]}/{t[1]} = {100 * t[0] / t[1]:.0f}%" if t[1] else "n/a"
        fa = lambda s: s["rest_false_activation"][0] + s["confounder_false_activation"][0] + s["unprompted_actions"]
        md = ["# Cue-trained CNN-BiLSTM against the rule (PROTOCOL.md H)", "",
              f"Runs: {', '.join(Path(d).name for d in dirs)}", "",
              "| path | single | double | REST false | facial false | unprompted | all trials correct |",
              "|---|---|---|---|---|---|---|"]
        for k, (s, _) in res.items():
            md.append(f"| {k} | {fmt(s['single_hit'])} | {fmt(s['double_hit'])} | {fmt(s['rest_false_activation'])} | "
                      f"{fmt(s['confounder_false_activation'])} | {s['unprompted_actions']} | {fmt(s['trial_accuracy'])} |")
        c1 = hyb["trial_accuracy"][0] > rule["trial_accuracy"][0]
        c2 = fa(hyb) <= fa(rule)
        pct = lambda t: 100 * t[0] / t[1] if t[1] else 0
        c3 = all(pct(rule[k]) - pct(hyb[k]) <= 5 for k in ("single_hit", "double_hit"))
        md += ["", f"Paired (McNemar, exact): rule right/hybrid wrong {n01}, hybrid right/rule wrong {n10}, p = {p:.3g}", "",
               "Decision rule H:",
               f"1. more trials correct: {'yes' if c1 else 'no'}",
               f"2. no more false activations ({fa(hyb)} vs {fa(rule)}): {'yes' if c2 else 'no'}",
               f"3. single and double hit rates each within 5 points: {'yes' if c3 else 'no'}",
               "", f"**Adopted: {'yes' if (c1 and c2 and c3) else 'no'}**"]
        Path(a.out).write_text("\n".join(md) + "\n")
        print("\n".join(md))


if __name__ == "__main__":
    main()
