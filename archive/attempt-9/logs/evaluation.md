# Controlled comparison

Same days for every creator version; each puzzle played 3 times by all three personas. Days: 2026-11-14, 2026-11-15, 2026-11-16, 2026-11-17, 2026-11-18, 2026-11-19, 2026-11-20, 2026-11-21, 2026-11-22, 2026-11-23.

ABLATION of v5: 3 playbook rules removed

| creator | solved: sports_fan | solved: entertainment_fan | solved: current_affairs_fan | mean solved | share in band | mean distance to band | calibration error |
|---|---|---|---|---|---|---|---|
| v0 | 7.37 | 7.27 | 7.13 | 7.26 | 0.21 | 1.27 | 2.51 |
| v5 | 6.20 | 6.40 | 6.00 | 6.20 | 0.67 | 0.44 | 0.68 |
| ablation_v5_no_playbook | 6.00 | 5.60 | 5.70 | 5.77 | 0.86 | 0.14 | 0.38 |

Calibration error: mean absolute gap, in words, between the creator's predicted solves and the actual mean, per day and persona (lower is better).

## v5 minus v0 (paired by day, bootstrap 95% interval)

- mean solved: -1.06  [-1.42, -0.73]  per day: -2.33, -1.56, -0.33, -1.00, -1.44, -0.89, -1.00, -0.78, -0.44, -0.78
- share in band: +0.46  [+0.26, +0.60]  per day: +0.67, +0.67, -0.11, +0.33, +0.67, +0.67, +0.67, +0.67, +0.00, +0.33
- mean distance to band: -0.82  [-1.07, -0.54]  per day: -1.00, -1.44, +0.11, -1.00, -1.33, -0.67, -1.00, -0.67, -0.44, -0.78

## ablation_v5_no_playbook minus v0 (paired by day, bootstrap 95% interval)

- mean solved: -1.49  [-1.87, -1.11]  per day: -1.89, -2.56, -0.56, -2.22, -1.33, -1.44, -1.67, -0.56, -1.56, -1.11
- share in band: +0.64  [+0.50, +0.78]  per day: +0.78, +1.00, +0.22, +0.78, +0.33, +0.56, +0.89, +0.67, +0.67, +0.56
- mean distance to band: -1.12  [-1.41, -0.81]  per day: -1.11, -1.89, -0.22, -1.67, -1.33, -0.56, -1.56, -0.67, -1.22, -1.00

Caveat: the interval resamples only 10 day(s) (one puzzle per version per day), so treat it as rough. Replays reduce player noise, not puzzle-to-puzzle noise.
