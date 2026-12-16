# MindAssist revision session: step by step

One person (you), one afternoon. About 50 minutes of recording plus setup and
breaks. Everything is logged automatically; you only follow the screen.

What it answers: R1-2 and R2-1 (cue-based ground truth), R1-5 (real latency),
R1-6 (false activations and missed commands with and without the gate), and
R2-3 (a single-operator task pilot, gate on against gate off).

---

## A. Once, before the day

1. **Get the branch.** Open Command Prompt in `D:\mindassist_work\bci\`:

   ```
   git fetch origin
   git checkout ijies-revision
   ```

   The kit is then in `D:\mindassist_work\bci\session\`, `blink_control\`
   has the fixed `main.py` and corrected gate, and `arduino\final_esp32.ino`
   already has the acknowledgment lines. If git refuses because of local
   changes, stop and tell me; don't force anything.

2. **Python packages.** Open Command Prompt in `D:\mindassist_work\bci\session\`:

   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Upload the firmware.** `arduino\final_esp32.ino` on this branch already
   has the 4 acknowledgment lines (see `ESP32_PATCH.md`). Upload it from the
   Arduino IDE and check that `ACK:DOOR` appears in the Serial Monitor.
   Use this full firmware, with the LCD and AHT21B connected, for every
   recorded run, so the results come from the code in the repository.

4. **Dry run, no hardware at all.** It opens the full-screen cue window with a
   simulated headset. Press SPACE to start, Esc to stop:

   ```
   python mindassist_session.py --participant TEST --block detection --simulate synthetic --com none --trials 10 --warmup 10
   python analyze_session.py sessions\TEST_* --out report_test
   ```

   Open `report_test\report.md`. If you see tables, the software is ready.
   Delete the `sessions\TEST_*` folders afterwards.

5. **Check the COM port** of the ESP32 in Windows Device Manager (Ports). The
   commands below use `COM5`; change it if yours differs.

---

## B. On the day: setup (15 min)

- Quiet room, normal light, sit comfortably about 60 cm from the screen.
- Clean your forehead with an alcohol wipe where the sensor sits. Ear clip on.
- Start the **ThinkGear Connector**, pair the headset.
- Plug in the ESP32. Close the Arduino Serial Monitor if it is open.
- The grey line at the bottom of the cue screen shows the signal:
  **0 = good contact, 200 = no contact.** Do not start a run until it shows 0.
  If it rises during a run, press Esc, fix the headset, and restart that run.

---

## C. The runs (in this order)

Every run starts with 30 s of "RELAX" while the headset settles, then the
trials. Press SPACE to start each run.

| # | Command | Time |
|---|---|---|
| 1 | `python mindassist_session.py --participant P01 --block detection --run 1 --gate corrected --com COM5` | ~7 min |
|   | *break, 2-3 minutes, headset stays on* | |
| 2 | `python mindassist_session.py --participant P01 --block detection --run 2 --gate corrected --com COM5` | ~7 min |
|   | *break* | |
| 3 | `python mindassist_session.py --participant P01 --block task --gate off --com COM5` | ~6 min |
| 4 | `python mindassist_session.py --participant P01 --block task --gate corrected --com COM5` | ~6 min |
|   | *break* | |
| 5 | `python mindassist_session.py --participant P01 --block task --gate corrected --com COM5` | ~6 min |
| 6 | `python mindassist_session.py --participant P01 --block task --gate off --com COM5` | ~6 min |

Runs 3-6 alternate off / on / on / off so that tiredness affects both gate
settings equally.

---

## D. What to do for each cue

The screen shows "+" for one second, then the cue for three seconds.

| Cue on screen | What you do |
|---|---|
| BLINK ONCE | one deliberate blink |
| BLINK TWICE | two quick deliberate blinks |
| KEEP STILL | look at the screen, don't blink on purpose. A natural blink is fine and is part of what we measure |
| FROWN | frown once, no blink |
| RAISE YOUR EYEBROWS | raise them once, no blink |
| LOOK LEFT / LOOK RIGHT | move your eyes, not your head, then back |
| CLENCH YOUR JAW | clench once, then relax |
| TURN YOUR HEAD | turn your head to the left, then back, no blink |
| SAY YOUR NAME | say your name out loud once, no blink |
| OPEN THE DOOR | blink once |
| OPEN THE WINDOW | blink twice |

**Use your normal blink**, the way a real user would, as when the dataset was
recorded. Don't blink extra hard, and don't suppress natural blinks. The
numbers are only worth something if they reflect normal use. If you make a
mistake, just carry on; do not repeat the trial.

---

## E. Afterwards

```
python analyze_session.py sessions\P01_* --out report_P01
```

Then zip the whole `sessions` folder and `report_P01` and send them to me.

The session folders hold only a participant code (P01), timestamps and
headset values. No names.

---

## F. Pilot, then final session (decided before any real data)

The first full session (P01, runs 1-6 above) is the **pilot**. Every run logs the
CNN-BiLSTM's output for every blink, so the report scores the model veto
("rule + corrected gate + model veto") on the same trials without changing what
drove the servos.

**Decision rule for the model veto**, fixed on 1 December 2026 before the pilot:
the veto becomes part of the deployed system only if, pooled over the pilot's
two detection runs, it

1. lowers false activations (REST + facial movements + unprompted actions), and
2. lowers neither the single-blink nor the double-blink hit rate by more than 5
   percentage points,

compared with "rule + corrected gate 0.60". Otherwise the deployed system stays
as it is.

If the veto is adopted, `blink_control/main.py` gets the same veto, the system
is frozen and pushed, and the **final session** repeats runs 1-6 with
`--veto model` added to every command (for runs 3 and 6 the gate stays `off`,
so the crossover compares gate off and on with the veto in both). Only the
final session's results are reported as the evaluation; the pilot is reported
as the pilot.

---

## G. Pilot outcome and changes for the final session (3 December 2026)

Pilot: P01, a 23-year-old male volunteer using the system for the first time,
runs 1-6 above with a 1.0 s double-blink window and the original firmware.

**Model veto (rule F): not adopted.** Against "rule + corrected gate 0.60" in
the two detection runs it did not lower false activations (REST 0/20 and
facial movements 1/56 on both paths, unprompted 0.97/min on both) and it lowered
single-blink hits from 20/20 to 15/20.

**Double-blink window: 2.5 s.** In the pilot, 26 of 100 double blinks had a
strong second blink 1.5-3 s after the first, so they were dispatched as single
blinks. Replaying the pilot's blink packets: 1.0 s gives door 95/100, window
47/100; 2.0 s gives 93/67; 2.5 s gives 93/72; 3.0 s gives 94/80, with no change
in false activations. 2.5 s was chosen as the trade-off between window success
and how long a single blink waits before the door opens. It is set in
`blink_control/main.py` and is the kit's default (`--double-window`), and
every run records it.

**Firmware.** In the pilot each door/window command held the ESP32 for 7.0 s
(2.3 s of delays plus LCD writes during servo motion), so commands queued for
up to 28 s. `final_esp32.ino` now moves the servos without blocking and holds
LCD writes until the servos are still; two commands sent together are both
acknowledged at once.

**Final session.** First move the pilot out of the results:

```
mkdir pilot
move sessions\P01_* pilot\
```

Then runs 1-6 exactly as in section C (the 2.5 s window is the default), with
the full `final_esp32.ino` uploaded, and then the safety run:

| # | command | about |
|---|---|---|
| 7 | `python mindassist_session.py --participant P01 --block safety --gate corrected` | 2 min |

Safety run: before pressing SPACE, hold a lighter flame near the flame sensor
until the buzzer sounds, and keep it there for the whole run. The participant
follows the 10 DOOR/WINDOW cues as usual. Every command must come back
`BLOCKED` and no servo may move. Keep the flame a safe distance from wires
and the breadboard.

Then:

```
python analyze_session.py sessions\P01_* --out report_P01_final
```

Only the final session's results are reported as the evaluation; the pilot is
reported as the pilot, with the changes above.

---

## H. Cue-trained CNN-BiLSTM, tested on a new participant (fixed 3 December 2026, before any P02 data)

The repository's CNN-BiLSTM was trained on labels made by the headset's own
threshold-and-timing rule, so it can at best copy that rule. The pilot gives
labels that do not come from the headset: the cue on screen. A CNN-BiLSTM
blink-type classifier (single / double / none) is trained **only on P01's pilot
runs** (`pilot/P01_*`), with the cue as the label, and frozen (weights,
preprocessing and decision threshold committed) **before P02's session data is
opened**.

It is then evaluated on **all runs of every participant recorded after the
pilot** (P02, P03, ...; amended 3 December 2026 at 21:12, still before any of
their data was opened), pooled, replaying the logged packets, against "rule +
corrected gate 0.60" with the 2.5 s window on the same trials.

**Decision rule.** The cue-trained model becomes the deployed single/double
decision (threshold rule detects the blink, the CNN-BiLSTM decides its type,
the fuzzy gate confirms) only if, on these participants pooled, it

1. has a higher share of all trials correct,
2. has no more false activations (REST + facial movements + unprompted), and
3. lowers neither the single-blink nor the double-blink hit rate by more than
   5 percentage points.

Otherwise the deployed system stays as in section G and the result is reported
as a negative finding. If adopted, `blink_control/main.py` uses the frozen
model and a live confirmation session is run with it before it is described as
the deployed system.

---

## I. Two more participants: P03 (new) and P01 (returning) (fixed 15 December 2026, before either session)

**System.** Both sessions use the system exactly as in this commit: `blink_control/`,
`mind_state_control/`, `arduino/final_esp32.ino`, the corrected gate and the 2.5 s
window are not changed until both sessions are complete. No veto (`--veto` is not used).

**Runs (shortened, fixed 16 December 2026, before either session).** With the fan
and safety runs added, the full section C session would take about 70 minutes, and
tiredness alone can lower the results. Runs 5 and 6 of section C (the second
off/corrected task pair) are therefore dropped; the gate order is instead
counterbalanced across the two participants. About 45 minutes with breaks:

| # | P03 | P01 | Time |
|---|---|---|---|
| 1 | detection, run 1 | detection, run 1 | ~6 min |
| 2 | detection, run 2 | detection, run 2 | ~6 min |
| 3 | task, gate off | task, gate corrected | ~5 min |
| 4 | task, gate corrected | task, gate off | ~5 min |
| 5 | fan (below) | fan (below) | ~9 min |
| 6 | safety (section G) | safety (section G) | ~2.5 min |

Commands for P03 (for P01, replace the code and swap the gate of runs 3 and 4):

```
python mindassist_session.py --participant P03 --block detection --run 1 --gate corrected --com COM5
python mindassist_session.py --participant P03 --block detection --run 2 --gate corrected --com COM5
python mindassist_session.py --participant P03 --block task --gate off --com COM5
python mindassist_session.py --participant P03 --block task --gate corrected --com COM5
python mindassist_session.py --participant P03 --block fan --com COM5
python mindassist_session.py --participant P03 --block safety --gate corrected --com COM5
```

Breaks of 2-3 minutes after runs 2 and 4, headset on. Each participant therefore
gives 40 door and 40 window trials (20 per gate setting) instead of P02's 80 and 80;
results are reported per participant, so the smaller number shows as a wider interval.

**Who is in which result.**

- **New users (primary result): P02 and P03.** Neither had used the system and
  neither's data was used to design it. Reported per participant and pooled, with
  Wilson 95% intervals, on the same measures as P02: share of all trials correct,
  door and window task completion, single- and double-blink hits, false activations
  (REST, facial and head movements, unprompted actions per minute), latency and
  tiredness.
- **Returning user: P01**, reported separately and never pooled with P02 and P03,
  because his pilot runs were used to choose the 2.5 s window and to train the
  cue-trained model. His session shows the same person before (pilot: 1.0 s window,
  original firmware) and after (final system) the changes of section G.

**Rule H.** "Every participant recorded after the pilot" means the participants whose
data the model never saw: P02 and P03. The decision rule of section H is applied to
P02 and P03 pooled. P01's final runs are scored with the same script and reported
for information only; they do not enter the decision. Rule F (veto) is not revisited.

**Safety run.** A tea-light candle stands 10-15 cm from the flame sensor, away from
the wires, for the whole run. SPACE is pressed only when the LCD shows
"Flame Alert!" and the buzzer sounds. The run is valid only if every door and window
reply is `BLOCKED` and no servo moves; the kit now stops the run and writes
`FAILED.txt` at the first reply that is not `BLOCKED`. A failed safety run is repeated
(it checks the hardware, not the user), and the number of attempts is reported.

**Repeats and exclusions** as before: a run stopped for a technical reason (headset
contact, lost ESP32 connection, started by mistake) is deleted and repeated, and the
repeat is noted; every complete run is reported.

### Fan block (added to section I on 15 December 2026, before either session)

Each participant does one fan run (run 5) after the task runs and before the
safety run. About 9 minutes: 30 s settling, then eight 60 s blocks in a fixed ABBA order
(FOCUS, RELAX, RELAX, FOCUS, FOCUS, RELAX, RELAX, FOCUS) with 3 s between them.

| Cue on screen | What you do |
|---|---|
| FOCUS, count back from N in sevens, silently | count back from N in steps of 7 in your head, eyes on the screen, until the cue changes |
| RELAX, breathe slowly, eyes on the screen | breathe slowly, don't count or think about anything in particular |

The kit runs the fan controller of `mind_state_control/main_att.py` (the same
smoothing, fuzzy system, dead zone and PWM steps; see `FanController`) and sends
`FAN:<pwm>` to the ESP32 once per second. Blinks are logged, but no servo
command is sent during this run. The controller's every update is logged in
`fan.csv`.

**Fan controller correction.** While preparing this block we found that the
original `fuzzy_logic_att.py` let two sign conventions cancel: its meditation
rules gave high meditation a negative effect, and its conflict rules read a
negative meditation effect as a reason to speed up, so high meditation sped the
fan up. The meditation rules are corrected so that high meditation slows the fan,
as the paper describes; the original is kept as `fuzzy_logic_att_original.py`.
Both sessions use the corrected controller. No other part of the controller is
changed, and nothing in it is changed after the data.

**Who is in the fan result.** P01 and P03 both: the fan controller was not designed
or tuned on any session data, so P01's pilot does not bias it.

**Pre-stated test.** The ABBA order gives four adjacent FOCUS/RELAX pairs per run
(blocks 1-2, 3-4, 5-6, 7-8). For each pair we compare the mean net effect (the
fuzzy controller's command, positive = faster) of the FOCUS block with the RELAX
block. The fan is reported as following the instructed state only if, pooled over
P01 and P03, the FOCUS block is higher in at least 7 of the 8 pairs (one-sided
sign test, p < 0.05). Otherwise the paper reports that the fan controller was not
shown to follow the instructed state. Either way we also report, per participant
and block, the eSense attention and meditation, the net effect and the PWM change,
and how often the PWM sat at its 100 or 255 limit. The net effect is the primary
measure because the PWM accumulates steps and can stay at a limit.

---

## J. Fan controller v2 and P01's short session (fixed 16 December 2026, after P03, before P01)

**What P03 showed.** P03's fan run (controller v1, section I) followed the instruction
in the controller's command: the net effect was higher in FOCUS than in RELAX in all
4 pairs, and her eSense attention was higher in FOCUS (+10) and meditation higher
in RELAX (+9). But the fan itself did not slow down: v1 treats medium attention as
a reason to speed up, so at ordinary attention levels the PWM climbed to 255 and
stayed there (95-100% of updates at the limit).

**Controller v2.** One change in `mind_state_control/fuzzy_logic_att.py`: medium
attention is neutral and low attention slows the fan, so the attention rules mirror
the meditation rules. NeuroSky defines eSense values of 40-60 as neutral, which is the
reason for the change; nothing in it is fitted to P03's numbers. v1 is kept as
`fuzzy_logic_att_v1.py`. Every run now records the controller version in `meta.json`.

**P03 is not evidence for v2.** v2 was written after looking at P03's fan run.
`evaluation/revision/scripts/fan_v2_replay.py` replays her recorded attention and
meditation through v1 and v2; it is reported only as the reason for the change. P03's
fan result is reported as v1. The v1 test of section I (8 pairs over P01 and P03)
is not completed, because P01 now tests v2; this is said in the paper.

**P01's session (supersedes P01's part of section I).** P01 already knows the system,
so his session is short, about 20 minutes, with the LCD out of his view as for P03:

| # | Run | Time |
|---|---|---|
| 1 | task, gate corrected: the same person before (pilot) and after (final system) | ~5 min |
| | *break, 2-3 minutes, headset stays on* | |
| 2 | fan, controller v2: 16 blocks of 45 s (8 FOCUS/RELAX pairs) | ~14 min |

```
python mindassist_session.py --participant P01 --block task --gate corrected --com COM5
python mindassist_session.py --participant P01 --block fan --fan-blocks 16 --fan-block-s 45 --com COM5
```

No detection runs and no safety run (P03's safety run is valid). P01's task run is
compared with his pilot task runs at the same gate setting, and is not pooled with
P02 and P03 (section I).

**Pre-stated test of v2, on P01's fan run.**

1. In at least 7 of the 8 adjacent FOCUS/RELAX pairs, the FOCUS block has the higher
   mean net effect (one-sided sign test, p = 0.035).
2. The fan itself follows the instruction: the mean PWM change per block is positive
   over the FOCUS blocks and negative over the RELAX blocks.

Both met: the paper reports that the fan speeds up when the user focuses and slows
down when they relax. Only 1 met: the controller follows the user's state but the fan
speed does not reliably follow it. Neither: the fan control was not shown to follow
the user's state. Either way the per-block table (attention, meditation, net effect,
PWM, time at the limits) is reported, and nothing in v2 is changed after P01's data.
