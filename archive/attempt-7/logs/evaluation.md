# Controlled comparison

Same days for every creator version; each puzzle played 3 times by all three personas. Days: 2026-11-14, 2026-11-15, 2026-11-16, 2026-11-17, 2026-11-18, 2026-11-19, 2026-11-20, 2026-11-21, 2026-11-22, 2026-11-23.

ABLATION of v5: 5 playbook rules removed

| creator | solved: sports_fan | solved: entertainment_fan | solved: current_affairs_fan | mean solved | share in band | mean distance to band | calibration error |
|---|---|---|---|---|---|---|---|
| v0 | 7.33 | 7.23 | 7.33 | 7.30 | 0.12 | 1.31 | 2.56 |
| v5 | 6.13 | 5.93 | 5.90 | 5.99 | 0.91 | 0.09 | 0.38 |
| ablation_v5_no_playbook | 5.90 | 5.77 | 5.80 | 5.82 | 0.80 | 0.20 | 0.58 |

Calibration error: mean absolute gap, in words, between the creator's predicted solves and the actual mean, per day and persona (lower is better).

## v5 minus v0 (paired by day, bootstrap 95% interval)

- mean solved: -1.31  [-1.63, -0.98]  per day: -1.78, -1.44, -2.11, -0.89, -0.33, -0.78, -2.00, -1.22, -1.33, -1.22
- share in band: +0.79  [+0.61, +0.94]  per day: +1.00, +0.56, +1.00, +0.56, +0.22, +0.67, +1.00, +1.00, +1.00, +0.89
- mean distance to band: -1.22  [-1.54, -0.91]  per day: -1.67, -0.78, -2.00, -0.89, -0.44, -0.67, -2.00, -1.22, -1.33, -1.22

## ablation_v5_no_playbook minus v0 (paired by day, bootstrap 95% interval)

- mean solved: -1.48  [-1.90, -1.03]  per day: -2.00, -1.67, -1.44, -1.00, -0.11, -0.67, -2.33, -2.56, -1.33, -1.67
- share in band: +0.68  [+0.48, +0.84]  per day: +1.00, +0.78, +0.44, +0.67, +0.00, +0.67, +0.56, +0.67, +1.00, +1.00
- mean distance to band: -1.11  [-1.36, -0.84]  per day: -1.67, -1.00, -1.44, -1.00, -0.22, -0.67, -1.56, -0.89, -1.33, -1.33

Caveat: the interval resamples only 10 day(s) (one puzzle per version per day), so treat it as rough. Replays reduce player noise, not puzzle-to-puzzle noise.
