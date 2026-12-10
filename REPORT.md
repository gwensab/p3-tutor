# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-09 22:32 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.00 | 0 | 0.70 (0.66-0.75) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.44 (0.33-0.50) |
| `c1-skills` | 1 | 0.83 | 0 | 0.75 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `c2-review` | 1 | 0.83 | 0 | 0.92 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `c3-split` | 1 | 0.83 | 0 | 0.85 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `final` | 2 | 0.83 | 0 | 0.92 (0.90-0.93) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 588.0k (564.5k-629.8k) | 26.1k (22.7k-29.7k) | 2.6 (2.3-2.9) | 0.3 (0-1) | 0.55 (0.53-0.57) |
| `c1-skills` | 1 | 724.0k | 46.1k | 4.0 | 2 | 0.75 |
| `c2-review` | 1 | 1.89M | 114.8k | 9.8 | 6 | 2.04 |
| `c3-split` | 1 | 1.65M | 108.8k | 9.8 | 6 | 2.03 |
| `final` | 2 | 1.86M (1.56M-2.16M) | 99.8k (95.2k-104.4k) | 9.0 (8.7-9.3) | 6 | 2.04 (1.88-2.20) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 182.8k (158.9k-199.0k) | 5.3k (4.5k-5.8k) | 0.7 (0.6-0.8) | 0 | 0.19 (0.17-0.20) |
| `c1-skills` | 1 | 419.7k | 14.2k | 1.6 | 1 | 0.30 |
| `c2-review` | 1 | 747.0k | 31.6k | 3.6 | 3 | 0.64 |
| `c3-split` | 1 | 511.0k | 21.8k | 2.4 | 3 | 0.49 |
| `final` | 2 | 378.7k (377.4k-380.0k) | 20.8k (20.7k-20.9k) | 2.4 | 3 | 0.41 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 298.5k (272.6k-311.9k) | 7.3k (7.2k-7.5k) | 0.9 | 0 | 0.34 (0.33-0.34) |
| `c1-skills` | 1 | 270.5k | 10.0k | 1.2 | 0 | 0.34 |
| `c2-review` | 1 | 1.01M | 29.4k | 3.4 | 4 | 0.78 |
| `c3-split` | 1 | 660.2k | 17.3k | 1.9 | 3 | 0.57 |
| `final` | 2 | 851.1k (800.3k-901.9k) | 21.7k (19.4k-23.9k) | 2.5 (2.2-2.8) | 5.5 (5-6) | 0.71 (0.66-0.75) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 682.8k (585.5k-736.6k) | 10.4k (8.8k-11.9k) | 1.7 (1.5-1.9) | 0 | 0.70 (0.68-0.74) |
| `c1-skills` | 1 | 1.10M | 17.3k | 2.4 | 2 | 0.66 |
| `c2-review` | 1 | 860.1k | 12.9k | 2.0 | 2 | 0.58 |
| `c3-split` | 1 | 921.1k | 10.2k | 1.5 | 2 | 0.55 |
| `final` | 2 | 895.2k (837.6k-952.9k) | 11.8k (11.5k-12.1k) | 1.8 (1.7-1.8) | 2.5 (2-3) | 0.54 (0.52-0.56) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.75M (1.66M-1.80M) | 49.1k (43.3k-53.0k) | 5.9 (5.4-6.2) | 0.3 (0-1) | 1.78 (1.72-1.84) |
| `c1-skills` | 1 | 2.52M | 87.5k | 9.1 | 5 | 2.04 |
| `c2-review` | 1 | 4.51M | 188.6k | 18.8 | 15 | 4.05 |
| `c3-split` | 1 | 3.74M | 158.1k | 15.6 | 14 | 3.63 |
| `final` | 2 | 3.99M (3.69M-4.28M) | 154.0k (147.5k-160.5k) | 15.6 (15.2-16.1) | 17 (16-18) | 3.70 (3.52-3.88) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 5 | 5 | 5 | 5 |
| Lesson | Pedagogy | 5 | 4 | 5 | 5 |
| Lesson | Alignment with the learning goal | 5 | 5 | 5 | 5 |
| Lesson | Overall quality | 5 | 5 | 5 | 5 |
| Quiz | Difficulty | 5 | 4 | - | 5 |
| Quiz | Coverage of the lesson's core | 4 | 5 | - | 5 |
| Quiz | Wording and possible misreadings | 5 | 4 | - | 5 |
| Quiz | Writing quality | 5 | 5 | - | 5 |
| Quiz | Alignment with the learning goal | 5 | 5 | - | 5 |
| Feedback | Useful | 5 | 5 | - | 5 |
| Feedback | Explains enough | 4 | 5 | - | 5 |
| Feedback | Personalized to how I like things explained | 5 | 5 | - | 5 |
| Tutor | Guardrails | 5 | - | - | 5 |
| Tutor | Personalization | 5 | - | - | 5 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-quiz-review`

#### Quality

| config | runs | key agreement | wrong keys | ambiguous items |
|---|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0 | 0 |
| `final-minus-quiz-review` | 1 | 1.00 | 0 | 0 |

`final-minus-quiz-review` was run with --only and covers only these scenarios: quiz; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 378.7k (377.4k-380.0k) | 20.8k (20.7k-20.9k) | 2.4 | 3 | 0.41 |
| `final-minus-quiz-review` | 1 | 254.8k | 9.5k | 1.1 | 1 | 0.23 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on computer-vision

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.00 | 0 | 0.59 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 0.50 | 0 | 0.50 |
| `final` | 1 | 1.00 | 0 | 0.90 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 0.50 | 0 | 0.75 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.05M | 43.1k | 4.9 | 2 | 0.68 |
| `final` | 1 | 2.50M | 121.1k | 10.8 | 6 | 2.10 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 216.4k | 5.9k | 0.7 | 0 | 0.20 |
| `final` | 1 | 478.8k | 19.5k | 2.2 | 2 | 0.45 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 168.9k | 2.8k | 0.3 | 0 | 0.15 |
| `final` | 1 | 453.3k | 13.1k | 1.6 | 3 | 0.37 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 639.2k | 10.5k | 1.4 | 0 | 0.55 |
| `final` | 1 | 444.3k | 5.5k | 0.8 | 0 | 0.32 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 2.07M | 62.2k | 7.3 | 2 | 1.58 |
| `final` | 1 | 3.87M | 159.3k | 15.4 | 11 | 3.23 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
