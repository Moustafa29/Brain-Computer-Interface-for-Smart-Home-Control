# MindAssist revision session report

Ground truth is the cue shown on screen, logged independently of the headset's blink detector.
A blink counts for a trial if it starts between 0.10 s after cue onset and 1.0 s after the cue disappears.

## Detection block (2 session(s), participants: P01)

| path | single cue -> single | double cue -> double | REST -> action (false) | confounder -> action (false) | unprompted / min | all trials correct |
|---|---|---|---|---|---|---|
| rule (no gate) | 20/20 = 100% [84-100] | 9/20 = 45% [26-66] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.97 | 104/116 = 90% [83-94] |
| rule + deployed gate 0.60 | 20/20 = 100% [84-100] | 8/20 = 40% [22-61] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.97 | 103/116 = 89% [82-93] |
| rule + corrected gate 0.60 | 20/20 = 100% [84-100] | 9/20 = 45% [26-66] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.97 | 104/116 = 90% [83-94] |
| rule + corrected gate 0.70 | 10/20 = 50% [30-70] | 7/20 = 35% [18-57] | 0/20 = 0% [0-16] | 0/56 = 0% [0-6] | 0.64 | 93/116 = 80% [72-86] |
| rule + corrected gate 0.80 | 2/20 = 10% [3-30] | 1/20 = 5% [1-24] | 0/20 = 0% [0-16] | 0/56 = 0% [0-6] | 0.00 | 79/116 = 68% [59-76] |
| rule + model veto | 15/20 = 75% [53-89] | 10/20 = 50% [30-70] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.97 | 100/116 = 86% [79-91] |
| rule + corrected gate + model veto | 15/20 = 75% [53-89] | 10/20 = 50% [30-70] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.97 | 100/116 = 86% [79-91] |
| rule + model veto, model picks type | 15/20 = 75% [53-89] | 0/20 = 0% [0-16] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.97 | 90/116 = 78% [69-84] |

Paired against the rule on the same trials (McNemar, exact):

| path | rule right, path wrong | path right, rule wrong | p |
|---|---|---|---|
| rule + deployed gate 0.60 | 1 | 0 | 1 |
| rule + corrected gate 0.60 | 0 | 0 | 1 |
| rule + corrected gate 0.70 | 13 | 2 | 0.00739 |
| rule + corrected gate 0.80 | 26 | 1 | 4.17e-07 |
| rule + model veto | 6 | 2 | 0.289 |
| rule + corrected gate + model veto | 6 | 2 | 0.289 |
| rule + model veto, model picks type | 14 | 0 | 0.000122 |

False activations by confounder (rule, no gate | rule + corrected gate 0.60):

- FROWN: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]
- EYEBROWS: 1/8 = 12% [2-47] | 1/8 = 12% [2-47]
- LOOK_LEFT: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]
- LOOK_RIGHT: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]
- JAW: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]
- HEAD_TURN: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]
- TALK: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]

## Task block (4 session(s), participants: P01)

| path | single cue -> single | double cue -> double | REST -> action (false) | confounder -> action (false) | unprompted / min | all trials correct |
|---|---|---|---|---|---|---|
| rule (no gate) | 75/80 = 94% [86-97] | 38/80 = 48% [37-58] | n/a | n/a | 0.72 | 113/160 = 71% [63-77] |
| rule + deployed gate 0.60 | 75/80 = 94% [86-97] | 38/80 = 48% [37-58] | n/a | n/a | 0.72 | 113/160 = 71% [63-77] |
| rule + corrected gate 0.60 | 75/80 = 94% [86-97] | 38/80 = 48% [37-58] | n/a | n/a | 0.72 | 113/160 = 71% [63-77] |
| rule + corrected gate 0.70 | 41/80 = 51% [40-62] | 19/80 = 24% [16-34] | n/a | n/a | 0.57 | 60/160 = 38% [30-45] |
| rule + corrected gate 0.80 | 2/80 = 2% [1-9] | 1/80 = 1% [0-7] | n/a | n/a | 0.19 | 3/160 = 2% [1-5] |
| rule + model veto | 67/80 = 84% [74-90] | 32/80 = 40% [30-51] | n/a | n/a | 0.72 | 99/160 = 62% [54-69] |
| rule + corrected gate + model veto | 67/80 = 84% [74-90] | 32/80 = 40% [30-51] | n/a | n/a | 0.72 | 99/160 = 62% [54-69] |
| rule + model veto, model picks type | 68/80 = 85% [76-91] | 0/80 = 0% [0-5] | n/a | n/a | 0.72 | 68/160 = 42% [35-50] |

Paired against the rule on the same trials (McNemar, exact):

| path | rule right, path wrong | path right, rule wrong | p |
|---|---|---|---|
| rule + deployed gate 0.60 | 0 | 0 | 1 |
| rule + corrected gate 0.60 | 0 | 0 | 1 |
| rule + corrected gate 0.70 | 53 | 0 | 2.22e-16 |
| rule + corrected gate 0.80 | 111 | 1 | 4.35e-32 |
| rule + model veto | 14 | 0 | 0.000122 |
| rule + corrected gate + model veto | 14 | 0 | 0.000122 |
| rule + model veto, model picks type | 46 | 1 | 6.82e-13 |

Live gate setting per task session (what actually drove the servos):

- gate **corrected** (P01_task_corrected_20261203_191231): door 19/20 = 95% [76-99], window 6/20 = 30% [15-52], unprompted 0.96/min
- gate **corrected** (P01_task_corrected_20261203_192003): door 19/20 = 95% [76-99], window 13/20 = 65% [43-82], unprompted 0.38/min
- gate **off** (P01_task_off_20261203_190529): door 18/20 = 90% [70-97], window 9/20 = 45% [26-66], unprompted 1.15/min
- gate **off** (P01_task_off_20261203_192722): door 19/20 = 95% [76-99], window 10/20 = 50% [30-70], unprompted 0.38/min

## Runs and self-rated tiredness

| run | gate | double-blink window | trials completed | tiredness (1 = not at all, 5 = very) |
|---|---|---|---|---|
| P01_detection_run1_corrected_20261203_184915 | corrected | 1.0 s | 58/58 | 1 |
| P01_detection_run2_corrected_20261203_185757 | corrected | 1.0 s | 58/58 | 1 |
| P01_task_corrected_20261203_191231 | corrected | 1.0 s | 40/40 | 2 |
| P01_task_corrected_20261203_192003 | corrected | 1.0 s | 40/40 | 2 |
| P01_task_off_20261203_190529 | off | 1.0 s | 40/40 | 2 |
| P01_task_off_20261203_192722 | off | 1.0 s | 40/40 | 2 |

## Replay check

- P01_detection_run1_corrected_20261203_184915: live actions 31, replayed 31, identical: yes
- P01_detection_run2_corrected_20261203_185757: live actions 29, replayed 29, identical: yes
- P01_task_corrected_20261203_191231: live actions 54, replayed 54, identical: yes
- P01_task_corrected_20261203_192003: live actions 42, replayed 42, identical: yes
- P01_task_off_20261203_190529: live actions 55, replayed 55, identical: yes
- P01_task_off_20261203_192722: live actions 50, replayed 50, identical: yes

## Latency (live run)

- double blink: second blink packet -> serial command: median 96 ms, IQR 91-102, p95 110, n=76
- serial command -> ESP32 acknowledgment: median 1638 ms, IQR 111-6040, p95 17313, n=259
- double blink: second blink packet -> ESP32 acknowledgment: median 5328 ms, IQR 206-12824, p95 28099, n=75
- single blink: blink packet -> serial command (includes the double-blink wait): median 1011 ms, IQR 1002-1015, p95 1016, n=185
- single blink dispatch, original main.py packet-driven loop (reconstructed): median 1501 ms, IQR 1300-1721, p95 1974, n=185
- cue onset -> serial command (includes human reaction time): median 2326 ms, IQR 2032-3012, p95 4862, n=232
- cue onset -> ESP32 acknowledgment (includes human reaction time): median 4921 ms, IQR 2324-9333, p95 19414, n=230

## Model inputs

- With inputs built as the original main.py built them, the model predicted 'no blink' at p >= 0.99 on 98% of 337 blink events.
- With inputs built as in training (carried-forward eSense and bands, session time), it predicted 'no blink' on 8%.
- Model inference time: median 89 ms, IQR 86-96, p95 107, n=337
