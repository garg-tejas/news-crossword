# Controlled comparison

Same days for every creator version; each puzzle played 3 times by all three personas. Days: 2026-11-24, 2026-11-25, 2026-11-26, 2026-11-27, 2026-11-28, 2026-11-29.

ABLATION of v5: 4 playbook rules removed

| creator | solved: sports_fan | solved: entertainment_fan | solved: current_affairs_fan | mean solved | share in band | mean distance to band | calibration error |
|---|---|---|---|---|---|---|---|
| v0 | 7.50 | 7.44 | 7.72 | 7.56 | 0.06 | 1.56 | 2.87 |
| v5 | 6.17 | 6.61 | 5.67 | 6.15 | 0.57 | 0.50 | 0.76 |
| ablation_v5_no_playbook | 5.56 | 6.67 | 5.83 | 6.02 | 0.74 | 0.33 | 0.59 |

Calibration error: mean absolute gap, in words, between the creator's predicted solves and the actual mean, per day and persona (lower is better).

## v5 minus v0 (paired by day, bootstrap 95% interval)

- mean solved: -1.41  [-2.07, -0.76]  per day: -0.89, -0.11, -2.78, -1.33, -1.89, -1.44
- share in band: +0.52  [+0.33, +0.70]  per day: +0.78, +0.11, +0.56, +0.33, +0.78, +0.56
- mean distance to band: -1.06  [-1.50, -0.56]  per day: -0.89, -0.11, -1.56, -0.56, -1.78, -1.44

## ablation_v5_no_playbook minus v0 (paired by day, bootstrap 95% interval)

- mean solved: -1.54  [-2.00, -1.11]  per day: -1.22, -1.67, -2.56, -1.11, -0.78, -1.89
- share in band: +0.69  [+0.43, +0.85]  per day: +0.89, +0.89, +0.89, +0.67, +0.11, +0.67
- mean distance to band: -1.22  [-1.54, -0.93]  per day: -1.00, -1.22, -1.89, -0.89, -0.78, -1.56

Caveat: the interval resamples only 6 day(s) (one puzzle per version per day), so treat it as rough. Replays reduce player noise, not puzzle-to-puzzle noise.
