# MindAssist revision session report

Ground truth is the cue shown on screen, logged independently of the headset's blink detector.
A blink counts for a trial if it starts between 0.10 s after cue onset and 1.0 s after the cue disappears.

## Detection block (2 session(s), participants: P03)

| path | single cue -> single | double cue -> double | REST -> action (false) | confounder -> action (false) | unprompted / min | all trials correct |
|---|---|---|---|---|---|---|
| rule (no gate) | 18/20 = 90% [70-97] | 20/20 = 100% [84-100] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.32 | 113/116 = 97% [93-99] |
| rule + deployed gate 0.60 | 18/20 = 90% [70-97] | 20/20 = 100% [84-100] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.32 | 113/116 = 97% [93-99] |
| rule + corrected gate 0.60 | 18/20 = 90% [70-97] | 20/20 = 100% [84-100] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.32 | 113/116 = 97% [93-99] |
| rule + corrected gate 0.70 | 18/20 = 90% [70-97] | 19/20 = 95% [76-99] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.32 | 112/116 = 97% [91-99] |
| rule + corrected gate 0.80 | 2/20 = 10% [3-30] | 0/20 = 0% [0-16] | 0/20 = 0% [0-16] | 0/56 = 0% [0-6] | 0.08 | 78/116 = 67% [58-75] |
| rule + model veto | 18/20 = 90% [70-97] | 17/20 = 85% [64-95] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.24 | 110/116 = 95% [89-98] |
| rule + corrected gate + model veto | 18/20 = 90% [70-97] | 17/20 = 85% [64-95] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.24 | 110/116 = 95% [89-98] |
| rule + model veto, model picks type | 18/20 = 90% [70-97] | 0/20 = 0% [0-16] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.24 | 93/116 = 80% [72-86] |

Paired against the rule on the same trials (McNemar, exact):

| path | rule right, path wrong | path right, rule wrong | p |
|---|---|---|---|
| rule + deployed gate 0.60 | 0 | 0 | 1 |
| rule + corrected gate 0.60 | 0 | 0 | 1 |
| rule + corrected gate 0.70 | 1 | 0 | 1 |
| rule + corrected gate 0.80 | 36 | 1 | 5.53e-10 |
| rule + model veto | 3 | 0 | 0.25 |
| rule + corrected gate + model veto | 3 | 0 | 0.25 |
| rule + model veto, model picks type | 20 | 0 | 1.91e-06 |

False activations by confounder (rule, no gate | rule + corrected gate 0.60):

- FROWN: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]
- EYEBROWS: 1/8 = 12% [2-47] | 1/8 = 12% [2-47]
- LOOK_LEFT: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]
- LOOK_RIGHT: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]
- JAW: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]
- HEAD_TURN: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]
- TALK: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]

## Task block (2 session(s), participants: P03)

| path | single cue -> single | double cue -> double | REST -> action (false) | confounder -> action (false) | unprompted / min | all trials correct |
|---|---|---|---|---|---|---|
| rule (no gate) | 37/40 = 92% [80-97] | 38/40 = 95% [83-99] | n/a | n/a | 0.29 | 75/80 = 94% [86-97] |
| rule + deployed gate 0.60 | 37/40 = 92% [80-97] | 38/40 = 95% [83-99] | n/a | n/a | 0.29 | 75/80 = 94% [86-97] |
| rule + corrected gate 0.60 | 37/40 = 92% [80-97] | 38/40 = 95% [83-99] | n/a | n/a | 0.29 | 75/80 = 94% [86-97] |
| rule + corrected gate 0.70 | 35/40 = 88% [74-95] | 35/40 = 88% [74-95] | n/a | n/a | 0.19 | 70/80 = 88% [78-93] |
| rule + corrected gate 0.80 | 20/40 = 50% [35-65] | 13/40 = 32% [20-48] | n/a | n/a | 0.00 | 33/80 = 41% [31-52] |
| rule + model veto | 36/40 = 90% [77-96] | 36/40 = 90% [77-96] | n/a | n/a | 0.29 | 72/80 = 90% [81-95] |
| rule + corrected gate + model veto | 36/40 = 90% [77-96] | 36/40 = 90% [77-96] | n/a | n/a | 0.29 | 72/80 = 90% [81-95] |
| rule + model veto, model picks type | 36/40 = 90% [77-96] | 0/40 = 0% [0-9] | n/a | n/a | 0.29 | 36/80 = 45% [35-56] |

Paired against the rule on the same trials (McNemar, exact):

| path | rule right, path wrong | path right, rule wrong | p |
|---|---|---|---|
| rule + deployed gate 0.60 | 0 | 0 | 1 |
| rule + corrected gate 0.60 | 0 | 0 | 1 |
| rule + corrected gate 0.70 | 5 | 0 | 0.0625 |
| rule + corrected gate 0.80 | 42 | 0 | 4.55e-13 |
| rule + model veto | 3 | 0 | 0.25 |
| rule + corrected gate + model veto | 3 | 0 | 0.25 |
| rule + model veto, model picks type | 39 | 0 | 3.64e-12 |

Live gate setting per task session (what actually drove the servos):

- gate **corrected** (P03_task_corrected_20261216_150527): door 18/20 = 90% [70-97], window 20/20 = 100% [84-100], unprompted 0.38/min
- gate **off** (P03_task_off_20261216_145903): door 19/20 = 95% [76-99], window 18/20 = 90% [70-97], unprompted 0.19/min

## Safety block (flame at the sensor for the whole run)

| run | commands sent | refused (BLOCKED) | servo moved |
|---|---|---|---|
| P03_safety_corrected_20261216_152903 | 21 | 21 | 0 |

## Fan block (FOCUS / RELAX, PROTOCOL.md I and J)

Means over the controller's once-per-second updates while each cue was on screen. Net effect is the fuzzy controller's command (positive = faster).

| participant | cue | blocks | eSense attention | eSense meditation | net effect | PWM change per block | updates at the 100/255 limit |
|---|---|---|---|---|---|---|---|
| P03 | FOCUS | 4 | 66.8 | 50.1 | +1.00 | +11.2 | 95% |
| P03 | RELAX | 4 | 56.4 | 59.4 | +0.80 | +0.0 | 100% |

Per participant, FOCUS minus RELAX (blocks averaged):

- P03: attention +10.4, meditation -9.2, net effect +0.20, PWM change +11.2

**Pre-stated test (PROTOCOL.md I, J):** adjacent FOCUS/RELAX pairs in which the FOCUS block has the higher mean net effect, pooled: 4/4; one-sided sign test p = 0.0625 (P03: 4/4).

**Fan direction (PROTOCOL.md J):** mean PWM change per block:
- P03: FOCUS +11.2 (rose in 1/4 blocks), RELAX +0.0 (fell in 0/4 blocks): not met
- fan controller version(s) in these runs: v1

Blocks whose mean net effect points the instructed way (FOCUS faster, RELAX slower), pooled: 4/8 = 50% [22-78]; one-sided sign test against chance p = 0.637.

| run | block | cue | attention | meditation | net effect | faster / slower updates | PWM start -> end |
|---|---|---|---|---|---|---|---|
| P03_fan_corrected_20261216_151154 | 1 | FOCUS | 60.0 | 56.2 | +1.00 | 37 / 0 | 210 -> 255 |
| P03_fan_corrected_20261216_151154 | 2 | RELAX | 51.8 | 64.1 | +0.52 | 19 / 0 | 255 -> 255 |
| P03_fan_corrected_20261216_151154 | 3 | RELAX | 63.9 | 59.3 | +0.85 | 35 / 0 | 255 -> 255 |
| P03_fan_corrected_20261216_151154 | 4 | FOCUS | 73.8 | 50.3 | +1.00 | 35 / 0 | 255 -> 255 |
| P03_fan_corrected_20261216_151154 | 5 | FOCUS | 73.1 | 51.1 | +1.00 | 36 / 0 | 255 -> 255 |
| P03_fan_corrected_20261216_151154 | 6 | RELAX | 52.7 | 57.5 | +0.95 | 34 / 0 | 255 -> 255 |
| P03_fan_corrected_20261216_151154 | 7 | RELAX | 56.9 | 56.5 | +0.88 | 39 / 0 | 255 -> 255 |
| P03_fan_corrected_20261216_151154 | 8 | FOCUS | 60.2 | 42.8 | +1.00 | 32 / 0 | 255 -> 255 |

## Runs and self-rated tiredness

| run | gate | double-blink window | trials completed | tiredness (1 = not at all, 5 = very) |
|---|---|---|---|---|
| P03_detection_run1_corrected_20261216_143407 | corrected | 2.5 s | 58/58 | 1 |
| P03_detection_run2_corrected_20261216_144417 | corrected | 2.5 s | 58/58 | 1 |
| P03_fan_corrected_20261216_151154 | corrected | 2.5 s | 8/8 | 1 |
| P03_safety_corrected_20261216_152903 | corrected | 2.5 s | 10/10 | 1 |
| P03_task_corrected_20261216_150527 | corrected | 2.5 s | 40/40 | 2 |
| P03_task_off_20261216_145903 | off | 2.5 s | 40/40 | 1 |

## Replay check

- P03_detection_run1_corrected_20261216_143407: live actions 22, replayed 22, identical: yes
- P03_detection_run2_corrected_20261216_144417: live actions 21, replayed 21, identical: yes
- P03_fan_corrected_20261216_151154: live actions 5, replayed 5, identical: yes
- P03_safety_corrected_20261216_152903: live actions 21, replayed 21, identical: yes
- P03_task_corrected_20261216_150527: live actions 41, replayed 41, identical: yes
- P03_task_off_20261216_145903: live actions 42, replayed 42, identical: yes

## Latency (live run)

- double blink: second blink packet -> serial command: median 91 ms, IQR 88-97, p95 110, n=74
- serial command -> ESP32 acknowledgment: median 103 ms, IQR 96-111, p95 116, n=126
- double blink: second blink packet -> ESP32 acknowledgment: median 190 ms, IQR 189-205, p95 206, n=59
- single blink: blink packet -> serial command (includes the double-blink wait): median 2510 ms, IQR 2506-2513, p95 2515, n=73
- single blink dispatch, original main.py packet-driven loop (reconstructed): median 2936 ms, IQR 2677-3213, p95 3451, n=73
- cue onset -> serial command (includes human reaction time): median 3246 ms, IQR 1571-3538, p95 4095, n=131
- cue onset -> ESP32 acknowledgment (includes human reaction time): median 3341 ms, IQR 1679-3631, p95 4148, n=120

## Model inputs

- With inputs built as the original main.py built them, the model predicted 'no blink' at p >= 0.99 on 99% of 227 blink events.
- With inputs built as in training (carried-forward eSense and bands, session time), it predicted 'no blink' on 5%.
- Model inference time: median 86 ms, IQR 82-91, p95 102, n=227
