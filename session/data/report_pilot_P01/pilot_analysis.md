# Pilot analysis (P01, 1.0 s window, original firmware)

Runs: 6

## 1. Double-blink cues by what the headset reported (100 cues)

| what happened | cues |
|---|---|
| two blinks of 60 or more within 1 s (correct) | 43 |
| second blink 60 or more, later than 1 s | 26 |
| second blink below 60 and later than 1 s | 10 |
| only one blink | 9 |
| first blink below 60 | 7 |
| second blink below 60, within 1 s | 5 |

Gap to a second blink of 60 or more (s): 0-0.5: 43, 0.5-1: 3, 1-1.5: 1, 1.5-2: 14, 2-2.5: 5, 2.5-3: 7, 3-5: 1

## 2. Pilot replayed with longer double-blink windows (detection and task runs pooled)

| window | single cues | double cues | REST false | facial false | unprompted / min | all trials |
|---|---|---|---|---|---|---|
| 1.0 s | 95/100 | 47/100 | 0/20 | 1/56 | 0.81 | 217/276 |
| 1.5 s | 95/100 | 50/100 | 0/20 | 1/56 | 0.75 | 220/276 |
| 2.0 s | 93/100 | 67/100 | 0/20 | 1/56 | 0.75 | 235/276 |
| 2.5 s | 93/100 | 72/100 | 0/20 | 1/56 | 0.75 | 240/276 |
| 3.0 s | 94/100 | 80/100 | 0/20 | 1/56 | 0.75 | 249/276 |

## 3. Episodes the rule (2.5 s window) would call single

151 episodes; cue says none 14, single 94, double 43.
Of the 43 intended double blinks among them, 74% have no second blink of any strength within the window in the headset's output.

