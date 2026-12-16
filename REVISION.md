# `ijies-revision` branch

Work for the resubmission of IJIES paper 20266758 (*MindAssist*), answering
the two reviewers' comments. `master` now points to the same commit as this
branch, so both show the revised work.

## What changed

| Where | Change | Reviewer comment |
|---|---|---|
| `blink_control/fuzzy_logic.py` | Corrected gate: confidence 0.60 at strength 60, never decreasing. The original is kept as `fuzzy_logic_original.py` | R1-6 |
| `blink_control/main.py` | Model inputs built as in training; single blink dispatched when the double-blink window ends; real model predictions in the log. Double-blink window 2.5 s, set from the pilot session (`session/PROTOCOL.md` G) | R1-5, R1-6 |
| `mind_state_control/fuzzy_logic_att.py` | Corrected fan controller: high meditation now slows the fan, as described; the original rules let two sign conventions cancel, so high meditation sped it up. The original is kept as `fuzzy_logic_att_original.py`. Found and fixed before the fan test (`session/PROTOCOL.md` I). v2 (after P03, before P01): medium attention is neutral, as NeuroSky defines eSense 40-60, so the fan can slow down; v1 kept as `fuzzy_logic_att_v1.py` (`session/PROTOCOL.md` J) | R2-3 |
| `arduino/final_esp32.ino` | Prints `ACK:DOOR` / `ACK:WINDOW` when a servo moves; door and window servos no longer block the loop (pilot: 7.0 s per command) | R1-5 |
| `evaluation/revision/` | Classical baselines, statistics, gate analysis, same-person overlap check, model input check. See its README | R1-6, R1-7, R2-4, R2-7 |
| `session/` | Kit for the cue-based headset sessions. See `session/PROTOCOL.md` (sections F-J: decisions fixed before the data they were judged on); safety runs stop unless every command is refused; the fan block tests the fan controller | R1-2, R1-5, R1-6, R2-1, R2-3 |
| `session/data/` | The sessions reported in the paper, with their reports: P01's pilot, the final system with two first-time users (P02, P03, including a logged safety run and P03's fan run), and P01's return (task run and the fan controller v2 test) | R1-2, R1-5, R1-6, R2-1, R2-3 |
| `blink_control/cue_model/` | CNN-BiLSTM trained on the pilot's cue labels, frozen before P02's session; not adopted on P02, nor on P02 and P03 pooled (PROTOCOL.md H, I) | R2-1, R2-4 |

## Findings the paper must reflect

1. **What drives the actuators.** Door and window are decided by the
   blink-strength threshold (60), the fuzzy gate and the 1 s pairing rule.
   The fan is driven by the fuzzy controller on the headset's eSense values.
   The CNN-BiLSTM models run alongside and are logged; neither drives an
   actuator.
2. **Rule against learned models.** Blink labels are produced by the
   threshold rule, so on these labels nothing can beat it: rule 93.0%,
   random forest 92.8%, CNN-BiLSTM 88.4% (session-grouped). Under noise and
   packet loss the rule also degrades less (`evaluation/04_robustness.md`).
3. **Model inputs in the original controller.** `time` was the Unix clock,
   not seconds since start; on recorded data this makes the model answer
   "no blink" on 100% of blinks (accuracy 91.4% → 31.7%). Fixed here.
4. **Single-blink latency.** A single blink cannot be dispatched before the
   double-blink window closes. The original loop added up to another second;
   the fixed loop dispatches when the window ends. The window was 1.0 s and is
   2.5 s in the final system, chosen from the pilot (`session/PROTOCOL.md` G).
   Measured on the hardware with P02: doubles leave the host 94 ms after the
   second blink and are acknowledged by the ESP32 at 205 ms (medians); singles
   leave at 2.51 s. P03's figures are within 15 ms of these.
5. **Dataset structure.** `all_data_labeled_final6.csv` holds 58 session ids:
   36 recordings of 1-2 minutes (the attention/relaxation data,
   5,929 rows), one 4-second fragment (id 16) and 21 blink-only recordings
   of 5-12 minutes (ids 37-57, 7,300 rows). 5,929 + 7,300 = 13,229.
6. **Participants.** Identity was not retained and some volunteers recorded
   more than once. The deployed detector has no trained parameters; for the
   learned models, grouping neighbouring sessions changes nothing
   (`evaluation/revision`).

7. **Cue-based sessions.** Final system, two first-time users: 455 of 472
   trials correct (96.4%; P02 267/276, P03 188/196). Safety: with a flame at
   the sensor for a whole run, all 21 commands refused (P03). Fan controller
   v2 (P01's return): fan speed rose in FOCUS and fell in RELAX on average, but
   the net effect was higher in FOCUS in 6 of 8 pairs, short of the pre-stated 7.

## Known issues not changed here

- `mind_state_control/main_att.py` builds its model features from every
  packet, inserting zeros on packets without band powers, and uses
  `np.std` (ddof 0) where training used pandas (ddof 1). Its model does not
  drive the fan, so the fan's behaviour is unaffected.
- The blink-strength history used for smoothing is not time-limited: a weak
  blink shortly after strong ones is averaged upward. This is the behaviour
  the data and the paper describe, so it is left as is.
- The model's `time` feature encodes position within a session (training
  sessions ran 0-729 s). In live runs much longer than that it leaves the
  training range.

