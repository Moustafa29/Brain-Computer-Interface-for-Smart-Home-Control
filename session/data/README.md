# Session data reported in the paper (Section 6.6, Table 4)

Every folder is one run, exactly as `mindassist_session.py` wrote it: `cues.csv` (what
was on screen and when), `packets.csv` (every headset packet), `events.csv` (every blink
event and each decision path's view of it), `actions.csv` (servo commands sent),
`acks.csv` (ESP32 replies), `legacy.csv`, `meta.json`, `tiredness.json`.

| folder | what |
|---|---|
| `pilot_P01/` | P01, 23-year-old man, first use of the system. Pilot: original controller (1.0 s double-blink window) and original firmware. 3 December 2026 |
| `final_P02/` | P02, 25-year-old man, first use of the system. Final system: 2.5 s window, revised firmware, frozen in the repository before the session. 6 December 2026 |
| `final_P03/` | P03, 26-year-old woman, first use of the system. Final system as frozen in protocol section I (commit `ae106d9`); shortened session: two detection runs, task runs gate off then corrected, fan run, safety run. 16 December 2026. The safety run is valid on the third attempt: in the first two the flame was taken away from the sensor before the run ended, and the kit stopped them (both deleted, not reported) |
| `returning_P01/` | P01 again (returning user, so never pooled with P02 and P03), 16 December 2026, PROTOCOL.md J: one task run (gate corrected) and the fan run with controller v2 (16 blocks of 45 s). The first task run was stopped and repeated because a servo wire was disconnected. After the fan run P01 said, unprompted, that in its second half he could not focus well: his mind was distracted and wandering. He had not seen any results |
| `report_returning_P01/` | `analyze_session.py` report on P01's return session |
| `excluded/` | P02's safety run: the flame alert was not active when the commands arrived (every reply is a plain `ACK`, none `BLOCKED`), so it does not test the interlock and is not reported |
| `report_pilot_P01/` | `analyze_session.py` report on the pilot, and `pilot_analysis.md` (why double blinks failed, the window what-if, the information available to a model) |
| `report_final_P03/` | `analyze_session.py` report on P03, `rule_H_cue_model_P02_P03.md` (PROTOCOL.md H judged on P02 and P03 pooled, as section I fixes), and `fan_v2_replay.md` (her fan input replayed through controller v1 and v2: the reason for v2, PROTOCOL.md J) |
| `report_final_P02/` | `analyze_session.py` report on the final session, and `rule_H_cue_model.md` (the cue-trained CNN-BiLSTM judged by PROTOCOL.md H) |

Not included: practice runs, and runs stopped for a technical reason before they were
complete (bad headset contact, a lost ESP32 connection, a run started by mistake). Every
complete run is here.

Participant names are not recorded; all participants gave informed consent.

Reproduce from the repository root:

```
python session/analyze_session.py "session/data/pilot_P01/P01_*" --out session/data/report_pilot_P01
python session/analyze_session.py "session/data/final_P02/P02_*" --out session/data/report_final_P02
python evaluation/revision/scripts/pilot_analysis.py session/data/pilot_P01 --out session/data/report_pilot_P01/pilot_analysis.md
python evaluation/revision/scripts/cue_model.py eval blink_control/cue_model "session/data/final_P02/P02_*" --out session/data/report_final_P02/rule_H_cue_model.md
python session/analyze_session.py "session/data/final_P03/P03_*" --out session/data/report_final_P03
python session/analyze_session.py "session/data/returning_P01/P01_*" --out session/data/report_returning_P01
python evaluation/revision/scripts/cue_model.py eval blink_control/cue_model "session/data/final_P02/P02_[dt]*" "session/data/final_P03/P03_[dt]*" --out session/data/report_final_P03/rule_H_cue_model_P02_P03.md
```
