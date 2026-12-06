# Cue-trained CNN-BiLSTM against the rule (PROTOCOL.md H)

Runs: P02_detection_run1_corrected_20261206_171148, P02_detection_run2_corrected_20261206_172340, P02_task_corrected_20261206_174554, P02_task_corrected_20261206_200125, P02_task_off_20261206_173758, P02_task_off_20261206_200949

| path | single | double | REST false | facial false | unprompted | all trials correct |
|---|---|---|---|---|---|---|
| rule + corrected gate 0.60, 2.5 s window | 97/100 = 97% | 96/100 = 96% | 0/20 = 0% | 2/56 = 4% | 44 | 267/276 = 97% |
| hybrid: rule + cue-trained CNN-BiLSTM | 62/100 = 62% | 98/100 = 98% | 0/20 = 0% | 2/56 = 4% | 35 | 234/276 = 85% |

Paired (McNemar, exact): rule right/hybrid wrong 35, hybrid right/rule wrong 2, p = 1.02e-08

Decision rule H:
1. more trials correct: no
2. no more false activations (37 vs 46): yes
3. single and double hit rates each within 5 points: no

**Adopted: no**
