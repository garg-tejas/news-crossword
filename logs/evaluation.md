# Controlled comparison

Same days for every creator version; each puzzle played 3 times by all three personas. Days: 2026-12-01, 2026-12-02, 2026-12-03, 2026-12-04, 2026-12-05, 2026-12-06.

ABLATION of v5: 2 playbook rules removed

| creator | solved: sports_fan | solved: entertainment_fan | solved: current_affairs_fan | mean solved | share in band | mean distance to band | calibration error |
|---|---|---|---|---|---|---|---|
| v0 | 8.00 | 7.78 | 7.61 | 7.80 | 0.02 | 1.80 | 3.15 |
| v5 | 6.22 | 6.11 | 6.17 | 6.17 | 0.67 | 0.41 | 0.52 |
| ablation_v5_no_playbook | 6.00 | 5.67 | 5.28 | 5.65 | 0.67 | 0.41 | 0.70 |

Calibration error: mean absolute gap, in words, between the creator's predicted solves and the actual mean, per day and persona (lower is better).

## v5 minus v0 (paired by day, bootstrap 95% interval)

- mean solved: -1.63  [-1.98, -1.26]  per day: -1.67, -1.22, -2.22, -0.89, -1.78, -2.00
- share in band: +0.65  [+0.46, +0.85]  per day: +1.00, +0.33, +0.89, +0.44, +0.44, +0.78
- mean distance to band: -1.39  [-1.61, -1.15]  per day: -1.33, -1.22, -1.67, -0.89, -1.44, -1.78

## ablation_v5_no_playbook minus v0 (paired by day, bootstrap 95% interval)

- mean solved: -2.15  [-2.65, -1.65]  per day: -2.89, -2.89, -2.22, -1.22, -1.56, -2.11
- share in band: +0.65  [+0.48, +0.81]  per day: +0.33, +0.56, +0.78, +0.67, +0.56, +1.00
- mean distance to band: -1.39  [-1.70, -1.04]  per day: -0.67, -1.56, -1.67, -1.22, -1.22, -2.00

Caveat: the interval resamples only 6 day(s) (one puzzle per version per day), so treat it as rough. Replays reduce player noise, not puzzle-to-puzzle noise.
