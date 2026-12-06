# MindAssist revision session report

Ground truth is the cue shown on screen, logged independently of the headset's blink detector.
A blink counts for a trial if it starts between 0.10 s after cue onset and 1.0 s after the cue disappears.

## Detection block (2 session(s), participants: P02)

| path | single cue -> single | double cue -> double | REST -> action (false) | confounder -> action (false) | unprompted / min | all trials correct |
|---|---|---|---|---|---|---|
| rule (no gate) | 19/20 = 95% [76-99] | 17/20 = 85% [64-95] | 0/20 = 0% [0-16] | 2/56 = 4% [1-12] | 0.81 | 110/116 = 95% [89-98] |
| rule + deployed gate 0.60 | 19/20 = 95% [76-99] | 17/20 = 85% [64-95] | 0/20 = 0% [0-16] | 2/56 = 4% [1-12] | 0.81 | 110/116 = 95% [89-98] |
| rule + corrected gate 0.60 | 19/20 = 95% [76-99] | 17/20 = 85% [64-95] | 0/20 = 0% [0-16] | 2/56 = 4% [1-12] | 0.81 | 110/116 = 95% [89-98] |
| rule + corrected gate 0.70 | 19/20 = 95% [76-99] | 17/20 = 85% [64-95] | 0/20 = 0% [0-16] | 2/56 = 4% [1-12] | 0.56 | 110/116 = 95% [89-98] |
| rule + corrected gate 0.80 | 15/20 = 75% [53-89] | 11/20 = 55% [34-74] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.16 | 101/116 = 87% [80-92] |
| rule + model veto | 18/20 = 90% [70-97] | 17/20 = 85% [64-95] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.56 | 110/116 = 95% [89-98] |
| rule + corrected gate + model veto | 18/20 = 90% [70-97] | 17/20 = 85% [64-95] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.56 | 110/116 = 95% [89-98] |
| rule + model veto, model picks type | 18/20 = 90% [70-97] | 1/20 = 5% [1-24] | 0/20 = 0% [0-16] | 1/56 = 2% [0-9] | 0.56 | 94/116 = 81% [73-87] |

Paired against the rule on the same trials (McNemar, exact):

| path | rule right, path wrong | path right, rule wrong | p |
|---|---|---|---|
| rule + deployed gate 0.60 | 0 | 0 | 1 |
| rule + corrected gate 0.60 | 0 | 0 | 1 |
| rule + corrected gate 0.70 | 0 | 0 | 1 |
| rule + corrected gate 0.80 | 10 | 1 | 0.0117 |
| rule + model veto | 1 | 1 | 1 |
| rule + corrected gate + model veto | 1 | 1 | 1 |
| rule + model veto, model picks type | 17 | 1 | 0.000145 |

False activations by confounder (rule, no gate | rule + corrected gate 0.60):

- FROWN: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]
- EYEBROWS: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]
- LOOK_LEFT: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]
- LOOK_RIGHT: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]
- JAW: 1/8 = 12% [2-47] | 1/8 = 12% [2-47]
- HEAD_TURN: 1/8 = 12% [2-47] | 1/8 = 12% [2-47]
- TALK: 0/8 = 0% [0-32] | 0/8 = 0% [0-32]

## Task block (4 session(s), participants: P02)

| path | single cue -> single | double cue -> double | REST -> action (false) | confounder -> action (false) | unprompted / min | all trials correct |
|---|---|---|---|---|---|---|
| rule (no gate) | 78/80 = 98% [91-99] | 79/80 = 99% [93-100] | n/a | n/a | 1.58 | 157/160 = 98% [95-99] |
| rule + deployed gate 0.60 | 78/80 = 98% [91-99] | 79/80 = 99% [93-100] | n/a | n/a | 1.58 | 157/160 = 98% [95-99] |
| rule + corrected gate 0.60 | 78/80 = 98% [91-99] | 79/80 = 99% [93-100] | n/a | n/a | 1.58 | 157/160 = 98% [95-99] |
| rule + corrected gate 0.70 | 73/80 = 91% [83-96] | 72/80 = 90% [81-95] | n/a | n/a | 1.58 | 145/160 = 91% [85-94] |
| rule + corrected gate 0.80 | 24/80 = 30% [21-41] | 16/80 = 20% [13-30] | n/a | n/a | 0.91 | 40/160 = 25% [19-32] |
| rule + model veto | 77/80 = 96% [90-99] | 76/80 = 95% [88-98] | n/a | n/a | 1.58 | 153/160 = 96% [91-98] |
| rule + corrected gate + model veto | 77/80 = 96% [90-99] | 76/80 = 95% [88-98] | n/a | n/a | 1.58 | 153/160 = 96% [91-98] |
| rule + model veto, model picks type | 77/80 = 96% [90-99] | 1/80 = 1% [0-7] | n/a | n/a | 1.58 | 78/160 = 49% [41-56] |

Paired against the rule on the same trials (McNemar, exact):

| path | rule right, path wrong | path right, rule wrong | p |
|---|---|---|---|
| rule + deployed gate 0.60 | 0 | 0 | 1 |
| rule + corrected gate 0.60 | 0 | 0 | 1 |
| rule + corrected gate 0.70 | 12 | 0 | 0.000488 |
| rule + corrected gate 0.80 | 117 | 0 | 1.2e-35 |
| rule + model veto | 4 | 0 | 0.125 |
| rule + corrected gate + model veto | 4 | 0 | 0.125 |
| rule + model veto, model picks type | 79 | 0 | 3.31e-24 |

Live gate setting per task session (what actually drove the servos):

- gate **corrected** (P02_task_corrected_20261206_174554): door 19/20 = 95% [76-99], window 20/20 = 100% [84-100], unprompted 0.38/min
- gate **corrected** (P02_task_corrected_20261206_200125): door 20/20 = 100% [84-100], window 20/20 = 100% [84-100], unprompted 3.25/min
- gate **off** (P02_task_off_20261206_173758): door 19/20 = 95% [76-99], window 19/20 = 95% [76-99], unprompted 2.68/min
- gate **off** (P02_task_off_20261206_200949): door 20/20 = 100% [84-100], window 20/20 = 100% [84-100], unprompted 0.00/min

## Runs and self-rated tiredness

| run | gate | double-blink window | trials completed | tiredness (1 = not at all, 5 = very) |
|---|---|---|---|---|
| P02_detection_run1_corrected_20261206_171148 | corrected | 2.5 s | 58/58 | 1 |
| P02_detection_run2_corrected_20261206_172340 | corrected | 2.5 s | 58/58 | 1 |
| P02_task_corrected_20261206_174554 | corrected | 2.5 s | 40/40 | 2 |
| P02_task_corrected_20261206_200125 | corrected | 2.5 s | 40/40 | 1 |
| P02_task_off_20261206_173758 | off | 2.5 s | 40/40 | 2 |
| P02_task_off_20261206_200949 | off | 2.5 s | 40/40 | 1 |

## Replay check

- P02_detection_run1_corrected_20261206_171148: live actions 25, replayed 25, identical: yes
- P02_detection_run2_corrected_20261206_172340: live actions 25, replayed 25, identical: yes
- P02_task_corrected_20261206_174554: live actions 44, replayed 44, identical: yes
- P02_task_corrected_20261206_200125: live actions 60, replayed 60, identical: yes
- P02_task_off_20261206_173758: live actions 54, replayed 54, identical: yes
- P02_task_off_20261206_200949: live actions 40, replayed 40, identical: yes

## Latency (live run)

- double blink: second blink packet -> serial command: median 94 ms, IQR 89-102, p95 163, n=117
- serial command -> ESP32 acknowledgment: median 110 ms, IQR 101-111, p95 117, n=248
- double blink: second blink packet -> ESP32 acknowledgment: median 205 ms, IQR 190-206, p95 268, n=117
- single blink: blink packet -> serial command (includes the double-blink wait): median 2511 ms, IQR 2507-2514, p95 2516, n=131
- single blink dispatch, original main.py packet-driven loop (reconstructed): median 2974 ms, IQR 2697-3306, p95 3494, n=132
- cue onset -> serial command (includes human reaction time): median 3301 ms, IQR 1538-3572, p95 4479, n=206
- cue onset -> ESP32 acknowledgment (includes human reaction time): median 3407 ms, IQR 1642-3683, p95 4590, n=206

## Model inputs

- With inputs built as the original main.py built them, the model predicted 'no blink' at p >= 0.99 on 98% of 366 blink events.
- With inputs built as in training (carried-forward eSense and bands, session time), it predicted 'no blink' on 3%.
- Model inference time: median 88 ms, IQR 84-95, p95 133, n=366
