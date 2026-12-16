# Cue-trained CNN-BiLSTM against the rule (PROTOCOL.md H)

Runs: P02_detection_run1_corrected_20261206_171148, P02_detection_run2_corrected_20261206_172340, P02_task_corrected_20261206_174554, P02_task_corrected_20261206_200125, P02_task_off_20261206_173758, P02_task_off_20261206_200949, P03_detection_run1_corrected_20261216_143407, P03_detection_run2_corrected_20261216_144417, P03_task_corrected_20261216_150527, P03_task_off_20261216_145903

| path | single | double | REST false | facial false | unprompted | all trials correct |
|---|---|---|---|---|---|---|
| rule + corrected gate 0.60, 2.5 s window | 152/160 = 95% | 154/160 = 96% | 0/40 = 0% | 3/112 = 3% | 51 | 455/472 = 96% |
| hybrid: rule + cue-trained CNN-BiLSTM | 104/160 = 65% | 157/160 = 98% | 0/40 = 0% | 2/112 = 2% | 40 | 411/472 = 87% |

Paired (McNemar, exact): rule right/hybrid wrong 48, hybrid right/rule wrong 4, p = 1.31e-10

Decision rule H:
1. more trials correct: no
2. no more false activations (42 vs 54): yes
3. single and double hit rates each within 5 points: no

**Adopted: no**
