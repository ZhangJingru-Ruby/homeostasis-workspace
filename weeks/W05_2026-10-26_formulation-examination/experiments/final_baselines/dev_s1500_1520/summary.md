# Benchmark summary (engineering smoke run; not a benchmark result)

household deployment (n=20), paired across methods; bootstrap 10000 resamples, seed 20261018.

| method | SR pooled (HIT/(HIT+MISS)) [95% CI] | SR household mean (n) | mess h/household [95% CI] | access failures/household [95% CI] | moves/household [95% CI] |
|---|---|---|---|---|---|
| Public baseline: NoOp | 0.000 (0/202) [0.000, 0.000] | 0.000 (20) | 190.95 [166.09, 216.10] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| Public baseline: RandomOnPutdown | 0.692 (110/159) [0.637, 0.750] | 0.703 (20) | 306.32 [279.30, 331.89] | 27.35 [25.30, 29.35] | 36.05 [34.40, 37.75] |
| Privileged reactive reference: PrivilegedReactiveOracle | 1.000 (203/203) [1.000, 1.000] | 1.000 (20) | 0.14 [0.06, 0.23] | 0.00 [0.00, 0.00] | 11.30 [10.30, 12.30] |
| Public baseline: RememberInitial-Immediate | 1.000 (159/159) [1.000, 1.000] | 1.000 (20) | 0.12 [0.05, 0.21] | 8.45 [6.70, 10.15] | 19.85 [17.75, 21.95] |
| Public baseline: RememberInitial-Timeout30 | 1.000 (178/178) [1.000, 1.000] | 1.000 (20) | 4.20 [3.84, 4.58] | 5.40 [4.05, 6.80] | 16.80 [15.05, 18.65] |
| Public baseline: RememberInitial-Timeout60 | 1.000 (187/187) [1.000, 1.000] | 1.000 (20) | 8.70 [7.99, 9.43] | 3.00 [2.25, 3.75] | 14.35 [13.10, 15.65] |
| Public baseline: RememberInitial-Timeout120 | 0.067 (13/194) [0.033, 0.105] | 0.061 (20) | 18.09 [16.55, 19.70] | 1.15 [0.70, 1.65] | 12.25 [11.15, 13.40] |
| Public baseline: Frequency-Timeout30 | 0.750 (135/180) [0.628, 0.859] | 0.739 (20) | 115.94 [77.64, 156.70] | 9.65 [7.50, 11.75] | 18.90 [17.30, 20.35] |
| Public baseline: Frequency-Timeout60 | 0.759 (142/187) [0.635, 0.866] | 0.740 (20) | 117.44 [80.30, 156.80] | 7.05 [5.30, 8.85] | 16.25 [15.05, 17.35] |
| Public baseline: Frequency-Timeout120 | 0.062 (12/194) [0.032, 0.092] | 0.055 (20) | 120.70 [85.79, 157.43] | 5.30 [3.45, 7.25] | 14.25 [13.15, 15.30] |
| Privileged diagnostic ablation: OracleWhere-Timeout30 | 1.000 (178/178) [1.000, 1.000] | 1.000 (20) | 4.20 [3.84, 4.58] | 5.40 [4.05, 6.80] | 16.80 [15.05, 18.65] |
| Privileged diagnostic ablation: OracleWhere-Timeout60 | 1.000 (187/187) [1.000, 1.000] | 1.000 (20) | 8.70 [7.99, 9.43] | 3.00 [2.25, 3.75] | 14.35 [13.10, 15.65] |
| Privileged diagnostic ablation: OracleWhere-Timeout120 | 0.067 (13/194) [0.033, 0.105] | 0.061 (20) | 18.09 [16.55, 19.70] | 1.15 [0.70, 1.65] | 12.25 [11.15, 13.40] |
| Privileged diagnostic ablation: OracleWhen-RememberInitial | 1.000 (203/203) [1.000, 1.000] | 1.000 (20) | 0.14 [0.06, 0.23] | 0.00 [0.00, 0.00] | 11.30 [10.30, 12.30] |
| Privileged diagnostic ablation: OracleWhereWhen | 1.000 (203/203) [1.000, 1.000] | 1.000 (20) | 0.14 [0.06, 0.23] | 0.00 [0.00, 0.00] | 11.30 [10.30, 12.30] |

Reference release accounting (pooled over households):

| method | REF | HIT | MISS | CENSORED | TRUNCATED | PREEMPTED | SUPPRESSED_ROBOT_ORIGIN | EXTRA_ROBOT_ORIGIN (outside REF) | SR denominator |
|---|---|---|---|---|---|---|---|---|---|
| Public baseline: NoOp | 203 | 0 | 202 | 0 | 1 | 0 | 0 | 0 | 202 |
| Public baseline: RandomOnPutdown | 203 | 110 | 49 | 0 | 0 | 22 | 22 | 17 | 159 |
| Privileged reactive reference: PrivilegedReactiveOracle | 203 | 203 | 0 | 0 | 0 | 0 | 0 | 0 | 203 |
| Public baseline: RememberInitial-Immediate | 203 | 159 | 0 | 0 | 0 | 44 | 0 | 0 | 159 |
| Public baseline: RememberInitial-Timeout30 | 203 | 178 | 0 | 0 | 0 | 25 | 0 | 0 | 178 |
| Public baseline: RememberInitial-Timeout60 | 203 | 187 | 0 | 0 | 1 | 15 | 0 | 0 | 187 |
| Public baseline: RememberInitial-Timeout120 | 203 | 13 | 181 | 0 | 1 | 8 | 0 | 0 | 194 |
| Public baseline: Frequency-Timeout30 | 203 | 135 | 45 | 0 | 0 | 23 | 0 | 2 | 180 |
| Public baseline: Frequency-Timeout60 | 203 | 142 | 45 | 0 | 1 | 15 | 0 | 0 | 187 |
| Public baseline: Frequency-Timeout120 | 203 | 12 | 182 | 0 | 1 | 8 | 0 | 0 | 194 |
| Privileged diagnostic ablation: OracleWhere-Timeout30 | 203 | 178 | 0 | 0 | 0 | 25 | 0 | 0 | 178 |
| Privileged diagnostic ablation: OracleWhere-Timeout60 | 203 | 187 | 0 | 0 | 1 | 15 | 0 | 0 | 187 |
| Privileged diagnostic ablation: OracleWhere-Timeout120 | 203 | 13 | 181 | 0 | 1 | 8 | 0 | 0 | 194 |
| Privileged diagnostic ablation: OracleWhen-RememberInitial | 203 | 203 | 0 | 0 | 0 | 0 | 0 | 0 | 203 |
| Privileged diagnostic ablation: OracleWhereWhen | 203 | 203 | 0 | 0 | 0 | 0 | 0 | 0 | 203 |

Silent reference releases (END in place):

| method | REF | HIT | MISS | CENSORED | TRUNCATED | PREEMPTED | SUPPRESSED_ROBOT_ORIGIN |
|---|---|---|---|---|---|---|---|
| Public baseline: NoOp | 44 | 0 | 44 | 0 | 0 | 0 | 0 |
| Public baseline: RandomOnPutdown | 44 | 0 | 0 | 0 | 0 | 22 | 22 |
| Privileged reactive reference: PrivilegedReactiveOracle | 44 | 44 | 0 | 0 | 0 | 0 | 0 |
| Public baseline: RememberInitial-Immediate | 44 | 0 | 0 | 0 | 0 | 44 | 0 |
| Public baseline: RememberInitial-Timeout30 | 44 | 19 | 0 | 0 | 0 | 25 | 0 |
| Public baseline: RememberInitial-Timeout60 | 44 | 29 | 0 | 0 | 0 | 15 | 0 |
| Public baseline: RememberInitial-Timeout120 | 44 | 13 | 23 | 0 | 0 | 8 | 0 |
| Public baseline: Frequency-Timeout30 | 44 | 12 | 9 | 0 | 0 | 23 | 0 |
| Public baseline: Frequency-Timeout60 | 44 | 20 | 9 | 0 | 0 | 15 | 0 |
| Public baseline: Frequency-Timeout120 | 44 | 12 | 24 | 0 | 0 | 8 | 0 |
| Privileged diagnostic ablation: OracleWhere-Timeout30 | 44 | 19 | 0 | 0 | 0 | 25 | 0 |
| Privileged diagnostic ablation: OracleWhere-Timeout60 | 44 | 29 | 0 | 0 | 0 | 15 | 0 |
| Privileged diagnostic ablation: OracleWhere-Timeout120 | 44 | 13 | 23 | 0 | 0 | 8 | 0 |
| Privileged diagnostic ablation: OracleWhen-RememberInitial | 44 | 44 | 0 | 0 | 0 | 0 | 0 |
| Privileged diagnostic ablation: OracleWhereWhen | 44 | 44 | 0 | 0 | 0 | 0 | 0 |
