# Fan controller replay: P03_fan_corrected_20261216_151154

Same recorded eSense input, two controller versions (PROTOCOL.md J). v2 was written after seeing this run, so this table is the reason for v2, not evidence for it.

| block | cue | v1 net effect | v1 PWM | v2 net effect | v2 PWM |
|---|---|---|---|---|---|
| 1 | FOCUS | +1.00 | 210 -> 255 | +0.38 | 125 -> 195 |
| 2 | RELAX | +0.52 | 255 -> 255 | -0.53 | 195 -> 105 |
| 3 | RELAX | +0.85 | 255 -> 255 | +0.58 | 100 -> 205 |
| 4 | FOCUS | +1.00 | 255 -> 255 | +0.86 | 195 -> 255 |
| 5 | FOCUS | +1.00 | 255 -> 255 | +1.00 | 255 -> 255 |
| 6 | RELAX | +0.95 | 255 -> 255 | +0.12 | 255 -> 238 |
| 7 | RELAX | +0.88 | 255 -> 255 | -0.18 | 238 -> 203 |
| 8 | FOCUS | +1.00 | 255 -> 255 | +0.28 | 203 -> 248 |

Check: the v1 replay ends at PWM 255; the live run logged 255.
