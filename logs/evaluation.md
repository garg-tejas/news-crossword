# Controlled comparison

Same days for every creator version; each puzzle played 3 times by all three personas. Days: 2026-12-19, 2026-12-20, 2026-12-21, 2026-12-22, 2026-12-23, 2026-12-24.

ABLATION of v5: 5 playbook rules removed

| creator | solved: sports_fan | solved: entertainment_fan | solved: current_affairs_fan | mean solved | share in band | mean distance to band | calibration error |
|---|---|---|---|---|---|---|---|
| v0 | 7.50 | 7.11 | 6.72 | 7.11 | 0.13 | 1.20 | 2.34 |
| v5 | 4.67 | 4.56 | 5.50 | 4.91 | 0.59 | 0.54 | 1.10 |
| ablation_v5_no_playbook | 5.72 | 6.67 | 5.94 | 6.11 | 0.59 | 0.50 | 0.76 |

Calibration error: mean absolute gap, in words, between the creator's predicted solves and the actual mean, per day and persona (lower is better).

## v5 minus v0 (paired by day, bootstrap 95% interval)

- mean solved: -2.20  [-3.09, -1.48]  per day: -2.33, -4.22, -0.89, -2.44, -1.78, -1.56
- share in band: +0.46  [+0.26, +0.70]  per day: +1.00, +0.11, +0.56, +0.44, +0.22, +0.44
- mean distance to band: -0.67  [-0.96, -0.44]  per day: -1.33, -0.33, -0.56, -0.44, -0.56, -0.78

## ablation_v5_no_playbook minus v0 (paired by day, bootstrap 95% interval)

- mean solved: -1.00  [-1.87, -0.39]  per day: -0.56, -3.00, -0.11, -0.67, -0.44, -1.22
- share in band: +0.46  [+0.33, +0.59]  per day: +0.44, +0.44, +0.22, +0.67, +0.33, +0.67
- mean distance to band: -0.70  [-1.02, -0.41]  per day: -0.56, -1.33, -0.11, -0.56, -0.67, -1.00

Caveat: the interval resamples only 6 day(s) (one puzzle per version per day), so treat it as rough. Replays reduce player noise, not puzzle-to-puzzle noise.
