# MindAssist revision session report

Ground truth is the cue shown on screen, logged independently of the headset's blink detector.
A blink counts for a trial if it starts between 0.10 s after cue onset and 1.0 s after the cue disappears.

## Task block (1 session(s), participants: P01)

| path | single cue -> single | double cue -> double | REST -> action (false) | confounder -> action (false) | unprompted / min | all trials correct |
|---|---|---|---|---|---|---|
| rule (no gate) | 18/20 = 90% [70-97] | 20/20 = 100% [84-100] | n/a | n/a | 0.38 | 38/40 = 95% [83-99] |
| rule + deployed gate 0.60 | 18/20 = 90% [70-97] | 19/20 = 95% [76-99] | n/a | n/a | 0.38 | 37/40 = 92% [80-97] |
| rule + corrected gate 0.60 | 18/20 = 90% [70-97] | 20/20 = 100% [84-100] | n/a | n/a | 0.38 | 38/40 = 95% [83-99] |
| rule + corrected gate 0.70 | 16/20 = 80% [58-92] | 18/20 = 90% [70-97] | n/a | n/a | 0.00 | 34/40 = 85% [71-93] |
| rule + corrected gate 0.80 | 0/20 = 0% [0-16] | 0/20 = 0% [0-16] | n/a | n/a | 0.00 | 0/40 = 0% [0-9] |
| rule + model veto | 18/20 = 90% [70-97] | 17/20 = 85% [64-95] | n/a | n/a | 0.19 | 35/40 = 88% [74-95] |
| rule + corrected gate + model veto | 18/20 = 90% [70-97] | 17/20 = 85% [64-95] | n/a | n/a | 0.19 | 35/40 = 88% [74-95] |
| rule + model veto, model picks type | 18/20 = 90% [70-97] | 0/20 = 0% [0-16] | n/a | n/a | 0.19 | 18/40 = 45% [31-60] |

Paired against the rule on the same trials (McNemar, exact):

| path | rule right, path wrong | path right, rule wrong | p |
|---|---|---|---|
| rule + deployed gate 0.60 | 1 | 0 | 1 |
| rule + corrected gate 0.60 | 0 | 0 | 1 |
| rule + corrected gate 0.70 | 4 | 0 | 0.125 |
| rule + corrected gate 0.80 | 38 | 0 | 7.28e-12 |
| rule + model veto | 3 | 0 | 0.25 |
| rule + corrected gate + model veto | 3 | 0 | 0.25 |
| rule + model veto, model picks type | 20 | 0 | 1.91e-06 |

Live gate setting per task session (what actually drove the servos):

- gate **corrected** (P01_task_corrected_20261216_200344): door 18/20 = 90% [70-97], window 20/20 = 100% [84-100], unprompted 0.38/min

## Fan block (FOCUS / RELAX, PROTOCOL.md I and J)

Means over the controller's once-per-second updates while each cue was on screen. Net effect is the fuzzy controller's command (positive = faster).

| participant | cue | blocks | eSense attention | eSense meditation | net effect | PWM change per block | updates at the 100/255 limit |
|---|---|---|---|---|---|---|---|
| P01 | FOCUS | 8 | 47.9 | 46.5 | -0.01 | +23.1 | 75% |
| P01 | RELAX | 8 | 49.8 | 59.0 | -0.40 | -23.2 | 68% |

Per participant, FOCUS minus RELAX (blocks averaged):

- P01: attention -1.8, meditation -12.5, net effect +0.38, PWM change +46.4

**Pre-stated test (PROTOCOL.md I, J):** adjacent FOCUS/RELAX pairs in which the FOCUS block has the higher mean net effect, pooled: 6/8; one-sided sign test p = 0.145 (P01: 6/8).

**Fan direction (PROTOCOL.md J):** mean PWM change per block:
- P01: FOCUS +23.1 (rose in 4/8 blocks), RELAX -23.2 (fell in 4/8 blocks): met
- fan controller version(s) in these runs: v2

Blocks whose mean net effect points the instructed way (FOCUS faster, RELAX slower), pooled: 11/16 = 69% [44-86]; one-sided sign test against chance p = 0.105.

| run | block | cue | attention | meditation | net effect | faster / slower updates | PWM start -> end |
|---|---|---|---|---|---|---|---|
| P01_fan_corrected_20261216_201158 | 1 | FOCUS | 66.8 | 62.9 | +0.13 | 13 / 3 | 103 -> 134 |
| P01_fan_corrected_20261216_201158 | 2 | RELAX | 55.8 | 63.7 | -0.51 | 3 / 19 | 141 -> 100 |
| P01_fan_corrected_20261216_201158 | 3 | RELAX | 55.4 | 57.4 | -0.00 | 0 / 0 | 100 -> 100 |
| P01_fan_corrected_20261216_201158 | 4 | FOCUS | 70.3 | 45.8 | +1.00 | 27 / 0 | 111 -> 246 |
| P01_fan_corrected_20261216_201158 | 5 | FOCUS | 51.0 | 39.4 | +0.25 | 7 / 0 | 251 -> 255 |
| P01_fan_corrected_20261216_201158 | 6 | RELAX | 52.8 | 56.1 | -0.15 | 0 / 4 | 255 -> 235 |
| P01_fan_corrected_20261216_201158 | 7 | RELAX | 43.8 | 64.6 | -1.00 | 0 / 28 | 225 -> 100 |
| P01_fan_corrected_20261216_201158 | 8 | FOCUS | 32.9 | 46.4 | -0.46 | 0 / 13 | 100 -> 100 |
| P01_fan_corrected_20261216_201158 | 9 | FOCUS | 33.0 | 46.3 | -0.77 | 0 / 20 | 100 -> 100 |
| P01_fan_corrected_20261216_201158 | 10 | RELAX | 36.1 | 52.5 | -0.62 | 0 / 18 | 100 -> 100 |
| P01_fan_corrected_20261216_201158 | 11 | RELAX | 47.3 | 63.3 | -0.48 | 0 / 12 | 100 -> 100 |
| P01_fan_corrected_20261216_201158 | 12 | FOCUS | 41.0 | 42.6 | -0.36 | 0 / 10 | 100 -> 100 |
| P01_fan_corrected_20261216_201158 | 13 | FOCUS | 44.2 | 49.5 | -0.00 | 0 / 0 | 100 -> 100 |
| P01_fan_corrected_20261216_201158 | 14 | RELAX | 56.4 | 54.8 | +0.11 | 3 / 0 | 100 -> 115 |
| P01_fan_corrected_20261216_201158 | 15 | RELAX | 50.5 | 59.7 | -0.54 | 1 / 15 | 115 -> 100 |
| P01_fan_corrected_20261216_201158 | 16 | FOCUS | 44.5 | 39.4 | +0.11 | 3 / 0 | 100 -> 115 |

## Runs and self-rated tiredness

| run | gate | double-blink window | trials completed | tiredness (1 = not at all, 5 = very) |
|---|---|---|---|---|
| P01_fan_corrected_20261216_201158 | corrected | 2.5 s | 16/16 | 1 |
| P01_task_corrected_20261216_200344 | corrected | 2.5 s | 40/40 | 1 |

## Replay check

- P01_fan_corrected_20261216_201158: live actions 2, replayed 2, identical: yes
- P01_task_corrected_20261216_200344: live actions 41, replayed 41, identical: yes

## Latency (live run)

- double blink: second blink packet -> serial command: median 187 ms, IQR 162-215, p95 402, n=20
- serial command -> ESP32 acknowledgment: median 111 ms, IQR 109-113, p95 117, n=41
- double blink: second blink packet -> ESP32 acknowledgment: median 299 ms, IQR 273-341, p95 503, n=20
- single blink: blink packet -> serial command (includes the double-blink wait): median 2509 ms, IQR 2503-2512, p95 2515, n=21
- single blink dispatch, original main.py packet-driven loop (reconstructed): median 2950 ms, IQR 2768-3143, p95 3872, n=21
- cue onset -> serial command (includes human reaction time): median 3338 ms, IQR 1879-3747, p95 4066, n=39
- cue onset -> ESP32 acknowledgment (includes human reaction time): median 3449 ms, IQR 1992-3858, p95 4176, n=39

## Model inputs

- With inputs built as the original main.py built them, the model predicted 'no blink' at p >= 0.99 on 95% of 64 blink events.
- With inputs built as in training (carried-forward eSense and bands, session time), it predicted 'no blink' on 8%.
- Model inference time: median 175 ms, IQR 137-206, p95 384, n=64
