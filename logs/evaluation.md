# Controlled comparison

Same days for every creator version; each puzzle played 3 times by all three personas. Days: 2026-12-08, 2026-12-09, 2026-12-10, 2026-12-11, 2026-12-12, 2026-12-13.

ABLATION of v5: 5 playbook rules removed

| creator | solved: sports_fan | solved: entertainment_fan | solved: current_affairs_fan | mean solved | share in band | mean distance to band | calibration error |
|---|---|---|---|---|---|---|---|
| v0 | 7.33 | 7.83 | 7.39 | 7.52 | 0.07 | 1.56 | 2.84 |
| v5 | 5.61 | 6.00 | 5.78 | 5.80 | 0.89 | 0.13 | 0.37 |
| ablation_v5_no_playbook | 5.83 | 5.83 | 5.17 | 5.61 | 0.85 | 0.17 | 0.38 |

Calibration error: mean absolute gap, in words, between the creator's predicted solves and the actual mean, per day and persona (lower is better).

## v5 minus v0 (paired by day, bootstrap 95% interval)

- mean solved: -1.72  [-2.26, -1.06]  per day: -1.89, -1.89, -2.67, -1.78, -0.22, -1.89
- share in band: +0.81  [+0.63, +0.96]  per day: +0.78, +1.00, +0.67, +1.00, +0.44, +1.00
- mean distance to band: -1.43  [-1.72, -1.02]  per day: -1.78, -1.78, -1.56, -1.33, -0.44, -1.67

## ablation_v5_no_playbook minus v0 (paired by day, bootstrap 95% interval)

- mean solved: -1.91  [-2.46, -1.19]  per day: -2.22, -2.11, -2.33, -1.67, -0.22, -2.89
- share in band: +0.78  [+0.56, +0.98]  per day: +1.00, +0.89, +1.00, +1.00, +0.44, +0.33
- mean distance to band: -1.39  [-1.83, -0.89]  per day: -2.00, -1.67, -2.00, -1.33, -0.44, -0.89

Caveat: the interval resamples only 6 day(s) (one puzzle per version per day), so treat it as rough. Replays reduce player noise, not puzzle-to-puzzle noise.
