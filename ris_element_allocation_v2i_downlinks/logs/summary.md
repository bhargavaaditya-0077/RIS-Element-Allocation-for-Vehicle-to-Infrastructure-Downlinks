
## s1_extra  (s1, 256 test drops, overrides: -)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| rainbow | 5 | 27.56 ± 2.40 | 27.56 ± 2.40 | 551.22 ± 47.95 | 0.67 ± 0.07 | 0.00 ± 0.00 | 23.07 ± 0.70 | 3.12 ± 0.87 | 98.11 ± 18.62 | 1277.85 ± 9.31 |
| ppo_scratch | 10 | 29.98 ± 1.56 | 29.98 ± 1.56 | 599.59 ± 31.15 | 0.66 ± 0.03 | 0.01 ± 0.01 | 24.20 ± 0.32 | 2.65 ± 0.35 | 105.28 ± 4.48 | 1281.44 ± 2.24 |
| ppo | 10 | 29.72 ± 0.78 | 29.72 ± 0.78 | 594.45 ± 15.59 | 0.62 ± 0.01 | 0.01 ± 0.00 | 24.07 ± 0.14 | 2.14 ± 0.07 | 110.01 ± 2.69 | 1283.81 ± 1.34 |
| greedy_oracle | 1 | 40.73 ± 1.04 | 40.73 ± 1.04 | 814.63 ± 20.77 | 0.55 ± 0.00 | 0.00 ± 0.00 | 22.42 ± 0.22 | 4.45 ± 0.21 | 110.14 ± 0.26 | 1283.87 ± 0.13 |
| coverage_greedy | 1 | 23.08 ± 0.48 | 23.08 ± 0.48 | 461.56 ± 9.66 | 0.66 ± 0.01 | 0.01 ± 0.01 | 24.02 ± 0.29 | 2.66 ± 0.18 | 93.91 ± 0.76 | 1275.75 ± 0.38 |
| sticky_cov_greedy | 1 | 20.43 ± 0.36 | 20.43 ± 0.36 | 408.58 ± 7.18 | 0.73 ± 0.01 | 0.02 ± 0.01 | 23.41 ± 0.34 | 3.80 ± 0.22 | 18.67 ± 0.46 | 1238.14 ± 0.23 |
| matching | 1 | 37.03 ± 0.72 | 36.98 ± 0.72 | 739.57 ± 14.38 | 0.45 ± 0.01 | 0.00 ± 0.00 | 15.63 ± 0.33 | 7.60 ± 0.28 | 107.37 ± 0.46 | 1282.49 ± 0.23 |

ST: reference minus policy on the same drops, 95% CI; Holm-corrected over the 54 tests of this file (difference and TOST families); margins: sum rate ±2 % of the reference, reliable ±0.3, owner changes ±2. Verdict = reference is better / worse / equivalent / inconclusive.

| reference | policy | metric | diff [95% CI] | margin | p diff (Holm) | p TOST (Holm) | verdict |
|---|---|---|---|---|---|---|---|
| ppo | rainbow | sum_rate | +2.16 [+1.96, +2.36] | ±0.59 | 0.000 | 1.000 | better |
| ppo | rainbow | reliable | +1.00 [+0.88, +1.13] | ±0.30 | 0.000 | 1.000 | better |
| ppo | rainbow | owner_changes | +11.90 [+11.58, +12.22] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | ppo_scratch | sum_rate | -0.26 [-0.38, -0.14] | ±0.59 | 0.000 | 0.000 | worse |
| ppo | ppo_scratch | reliable | -0.13 [-0.22, -0.06] | ±0.30 | 0.007 | 0.001 | worse |
| ppo | ppo_scratch | owner_changes | +4.73 [+4.56, +4.91] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | sum_rate | -11.01 [-11.48, -10.57] | ±0.59 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | reliable | +1.65 [+1.46, +1.83] | ±0.30 | 0.000 | 1.000 | better |
| ppo | greedy_oracle | owner_changes | -0.13 [-0.38, +0.11] | ±2.00 | 0.590 | 0.000 | equivalent |
| ppo | coverage_greedy | sum_rate | +6.64 [+6.31, +6.98] | ±0.59 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | reliable | +0.05 [-0.13, +0.22] | ±0.30 | 0.616 | 0.129 | inconclusive |
| ppo | coverage_greedy | owner_changes | +16.10 [+15.39, +16.82] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | sum_rate | +9.29 [+8.86, +9.73] | ±0.59 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | reliable | +0.66 [+0.45, +0.88] | ±0.30 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | owner_changes | +91.34 [+90.88, +91.81] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | matching | sum_rate | -7.31 [-7.60, -7.02] | ±0.59 | 0.000 | 1.000 | worse |
| ppo | matching | reliable | +8.44 [+8.12, +8.75] | ±0.30 | 0.000 | 1.000 | better |
| ppo | matching | owner_changes | +2.64 [+2.20, +3.08] | ±2.00 | 0.000 | 1.000 | worse |
| ppo_scratch | rainbow | sum_rate | +2.42 [+2.24, +2.60] | ±0.60 | 0.000 | 1.000 | better |
| ppo_scratch | rainbow | reliable | +1.13 [+1.03, +1.24] | ±0.30 | 0.000 | 1.000 | better |
| ppo_scratch | rainbow | owner_changes | +7.17 [+6.86, +7.48] | ±2.00 | 0.000 | 1.000 | worse |
| ppo_scratch | ppo | sum_rate | +0.26 [+0.14, +0.38] | ±0.60 | 0.000 | 0.000 | better |
| ppo_scratch | ppo | reliable | +0.13 [+0.06, +0.22] | ±0.30 | 0.007 | 0.001 | better |
| ppo_scratch | ppo | owner_changes | -4.73 [-4.91, -4.56] | ±2.00 | 0.000 | 1.000 | better |
| ppo_scratch | greedy_oracle | sum_rate | -10.75 [-11.24, -10.27] | ±0.60 | 0.000 | 1.000 | worse |
| ppo_scratch | greedy_oracle | reliable | +1.78 [+1.62, +1.94] | ±0.30 | 0.000 | 1.000 | better |
| ppo_scratch | greedy_oracle | owner_changes | -4.86 [-5.18, -4.56] | ±2.00 | 0.000 | 1.000 | better |
| ppo_scratch | coverage_greedy | sum_rate | +6.90 [+6.59, +7.23] | ±0.60 | 0.000 | 1.000 | better |
| ppo_scratch | coverage_greedy | reliable | +0.17 [+0.02, +0.33] | ±0.30 | 0.087 | 1.000 | inconclusive |
| ppo_scratch | coverage_greedy | owner_changes | +11.37 [+10.69, +12.06] | ±2.00 | 0.000 | 1.000 | worse |
| ppo_scratch | sticky_cov_greedy | sum_rate | +9.55 [+9.15, +9.96] | ±0.60 | 0.000 | 1.000 | better |
| ppo_scratch | sticky_cov_greedy | reliable | +0.79 [+0.59, +1.00] | ±0.30 | 0.000 | 1.000 | better |
| ppo_scratch | sticky_cov_greedy | owner_changes | +86.61 [+86.12, +87.11] | ±2.00 | 0.000 | 1.000 | worse |
| ppo_scratch | matching | sum_rate | -7.05 [-7.40, -6.72] | ±0.60 | 0.000 | 1.000 | worse |
| ppo_scratch | matching | reliable | +8.57 [+8.25, +8.88] | ±0.30 | 0.000 | 1.000 | better |
| ppo_scratch | matching | owner_changes | -2.09 [-2.49, -1.70] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | ppo_scratch | sum_rate | -2.42 [-2.60, -2.24] | ±0.55 | 0.000 | 1.000 | worse |
| rainbow | ppo_scratch | reliable | -1.13 [-1.24, -1.03] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | ppo_scratch | owner_changes | -7.17 [-7.48, -6.86] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | ppo | sum_rate | -2.16 [-2.36, -1.96] | ±0.55 | 0.000 | 1.000 | worse |
| rainbow | ppo | reliable | -1.00 [-1.13, -0.88] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | ppo | owner_changes | -11.90 [-12.22, -11.58] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | greedy_oracle | sum_rate | -13.17 [-13.71, -12.62] | ±0.55 | 0.000 | 1.000 | worse |
| rainbow | greedy_oracle | reliable | +0.65 [+0.48, +0.81] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | greedy_oracle | owner_changes | -12.03 [-12.40, -11.66] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | coverage_greedy | sum_rate | +4.48 [+4.25, +4.73] | ±0.55 | 0.000 | 1.000 | better |
| rainbow | coverage_greedy | reliable | -0.96 [-1.11, -0.81] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | coverage_greedy | owner_changes | +4.20 [+3.50, +4.91] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | sticky_cov_greedy | sum_rate | +7.13 [+6.83, +7.45] | ±0.55 | 0.000 | 1.000 | better |
| rainbow | sticky_cov_greedy | reliable | -0.34 [-0.54, -0.13] | ±0.30 | 0.007 | 1.000 | worse |
| rainbow | sticky_cov_greedy | owner_changes | +79.44 [+78.88, +80.01] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | matching | sum_rate | -9.47 [-9.78, -9.15] | ±0.55 | 0.000 | 1.000 | worse |
| rainbow | matching | reliable | +7.43 [+7.15, +7.71] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | matching | owner_changes | -9.26 [-9.78, -8.74] | ±2.00 | 0.000 | 1.000 | better |

## s1_position_only  (s1, 256 test drops, overrides: alignment.csi=position)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ddqn15k | 10 | 14.60 ± 1.34 | 14.58 ± 1.34 | 291.68 ± 26.80 | 0.27 ± 0.02 | 0.00 ± 0.00 | 8.10 ± 1.36 | 17.43 ± 0.48 | 88.17 ± 18.27 | 1272.89 ± 9.14 |
| ppo | 10 | 17.38 ± 1.17 | 17.38 ± 1.17 | 347.51 ± 23.48 | 0.32 ± 0.01 | 0.00 ± 0.00 | 11.64 ± 0.16 | 17.08 ± 0.02 | 98.42 ± 5.55 | 1278.01 ± 2.77 |
| il | 10 | 19.52 ± 1.40 | 19.51 ± 1.40 | 390.26 ± 28.09 | 0.30 ± 0.01 | 0.00 ± 0.00 | 11.10 ± 0.61 | 17.13 ± 0.03 | 87.29 ± 4.28 | 1272.45 ± 2.14 |
| hybrid | 5 | 20.76 ± 0.48 | 20.76 ± 0.48 | 415.19 ± 9.58 | 0.32 ± 0.00 | 0.00 ± 0.00 | 12.16 ± 0.05 | 17.07 ± 0.02 | 30.54 ± 2.72 | 1244.07 ± 1.36 |
| coverage_greedy | 1 | 23.51 ± 1.00 | 23.50 ± 1.00 | 470.06 ± 19.97 | 0.30 ± 0.01 | 0.00 ± 0.00 | 12.18 ± 0.33 | 17.04 ± 0.33 | 88.67 ± 0.96 | 1273.14 ± 0.48 |
| sticky_cov_greedy | 1 | 19.74 ± 0.80 | 19.74 ± 0.80 | 394.85 ± 16.05 | 0.33 ± 0.01 | 0.00 ± 0.00 | 12.21 ± 0.33 | 17.11 ± 0.33 | 10.64 ± 0.46 | 1234.12 ± 0.23 |
| greedy_oracle | 1 | 31.80 ± 1.01 | 31.76 ± 1.01 | 635.12 ± 20.12 | 0.28 ± 0.01 | 0.00 ± 0.00 | 12.05 ± 0.33 | 17.02 ± 0.33 | 105.89 ± 0.34 | 1281.75 ± 0.17 |
| matching | 1 | 20.16 ± 0.79 | 20.09 ± 0.78 | 401.70 ± 15.62 | 0.22 ± 0.01 | 0.00 ± 0.00 | 6.07 ± 0.29 | 17.90 ± 0.34 | 35.44 ± 0.44 | 1246.52 ± 0.22 |

ST: reference minus policy on the same drops, 95% CI; Holm-corrected over the 63 tests of this file (difference and TOST families); margins: sum rate ±2 % of the reference, reliable ±0.3, owner changes ±2. Verdict = reference is better / worse / equivalent / inconclusive.

| reference | policy | metric | diff [95% CI] | margin | p diff (Holm) | p TOST (Holm) | verdict |
|---|---|---|---|---|---|---|---|
| hybrid | ddqn15k | sum_rate | +6.16 [+5.73, +6.60] | ±0.42 | 0.000 | 1.000 | better |
| hybrid | ddqn15k | reliable | +4.05 [+3.89, +4.21] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | ddqn15k | owner_changes | -57.64 [-58.57, -56.67] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | ppo | sum_rate | +3.38 [+3.10, +3.67] | ±0.42 | 0.000 | 1.000 | better |
| hybrid | ppo | reliable | +0.52 [+0.43, +0.60] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | ppo | owner_changes | -67.88 [-68.35, -67.39] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | il | sum_rate | +1.24 [+0.77, +1.73] | ±0.42 | 0.000 | 1.000 | better |
| hybrid | il | reliable | +1.06 [+0.95, +1.16] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | il | owner_changes | -56.76 [-57.85, -55.63] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | coverage_greedy | sum_rate | -2.75 [-2.99, -2.51] | ±0.42 | 0.000 | 1.000 | worse |
| hybrid | coverage_greedy | reliable | -0.03 [-0.09, +0.03] | ±0.30 | 0.758 | 0.000 | equivalent |
| hybrid | coverage_greedy | owner_changes | -58.14 [-58.87, -57.40] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | sticky_cov_greedy | sum_rate | +1.02 [+0.79, +1.25] | ±0.42 | 0.000 | 1.000 | better |
| hybrid | sticky_cov_greedy | reliable | -0.05 [-0.13, +0.03] | ±0.30 | 0.694 | 0.000 | equivalent |
| hybrid | sticky_cov_greedy | owner_changes | +19.89 [+19.33, +20.45] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | greedy_oracle | sum_rate | -11.04 [-11.53, -10.53] | ±0.42 | 0.000 | 1.000 | worse |
| hybrid | greedy_oracle | reliable | +0.11 [+0.01, +0.21] | ±0.30 | 0.219 | 0.006 | equivalent |
| hybrid | greedy_oracle | owner_changes | -75.36 [-75.86, -74.87] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | matching | sum_rate | +0.60 [+0.09, +1.10] | ±0.42 | 0.121 | 1.000 | inconclusive |
| hybrid | matching | reliable | +6.08 [+5.83, +6.34] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | matching | owner_changes | -4.90 [-5.57, -4.22] | ±2.00 | 0.000 | 1.000 | better |
| ppo | ddqn15k | sum_rate | +2.77 [+2.49, +3.08] | ±0.35 | 0.000 | 1.000 | better |
| ppo | ddqn15k | reliable | +3.54 [+3.38, +3.70] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ddqn15k | owner_changes | +10.25 [+9.43, +11.06] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | il | sum_rate | -2.14 [-2.50, -1.75] | ±0.35 | 0.000 | 1.000 | worse |
| ppo | il | reliable | +0.54 [+0.42, +0.66] | ±0.30 | 0.000 | 1.000 | better |
| ppo | il | owner_changes | +11.13 [+10.09, +12.16] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | hybrid | sum_rate | -3.38 [-3.67, -3.10] | ±0.35 | 0.000 | 1.000 | worse |
| ppo | hybrid | reliable | -0.52 [-0.60, -0.43] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | hybrid | owner_changes | +67.88 [+67.39, +68.35] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | sum_rate | -6.14 [-6.59, -5.67] | ±0.35 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | reliable | -0.54 [-0.65, -0.43] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | owner_changes | +9.75 [+8.87, +10.62] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | sum_rate | -2.37 [-2.72, -2.01] | ±0.35 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | reliable | -0.57 [-0.69, -0.45] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | owner_changes | +87.78 [+87.31, +88.22] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | sum_rate | -14.43 [-14.96, -13.86] | ±0.35 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | reliable | -0.41 [-0.53, -0.29] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | owner_changes | -7.47 [-7.86, -7.11] | ±2.00 | 0.000 | 1.000 | better |
| ppo | matching | sum_rate | -2.78 [-3.23, -2.33] | ±0.35 | 0.000 | 1.000 | worse |
| ppo | matching | reliable | +5.57 [+5.30, +5.84] | ±0.30 | 0.000 | 1.000 | better |
| ppo | matching | owner_changes | +62.98 [+62.44, +63.51] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | sum_rate | -2.77 [-3.08, -2.49] | ±0.29 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | reliable | -3.54 [-3.70, -3.38] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | owner_changes | -10.25 [-11.06, -9.43] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | il | sum_rate | -4.91 [-5.18, -4.64] | ±0.29 | 0.000 | 1.000 | worse |
| ddqn15k | il | reliable | -3.00 [-3.15, -2.84] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | il | owner_changes | +0.88 [-0.22, +1.97] | ±2.00 | 0.473 | 1.000 | inconclusive |
| ddqn15k | hybrid | sum_rate | -6.16 [-6.60, -5.73] | ±0.29 | 0.000 | 1.000 | worse |
| ddqn15k | hybrid | reliable | -4.05 [-4.21, -3.89] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | hybrid | owner_changes | +57.64 [+56.67, +58.57] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | sum_rate | -8.91 [-9.53, -8.29] | ±0.29 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | reliable | -4.08 [-4.25, -3.92] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | owner_changes | -0.50 [-1.78, +0.78] | ±2.00 | 0.758 | 0.620 | inconclusive |
| ddqn15k | sticky_cov_greedy | sum_rate | -5.14 [-5.61, -4.67] | ±0.29 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | reliable | -4.10 [-4.28, -3.93] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | owner_changes | +77.53 [+76.62, +78.43] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | sum_rate | -17.20 [-17.81, -16.60] | ±0.29 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | reliable | -3.95 [-4.13, -3.76] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | owner_changes | -17.72 [-18.53, -16.94] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | matching | sum_rate | -5.56 [-5.94, -5.19] | ±0.29 | 0.000 | 1.000 | worse |
| ddqn15k | matching | reliable | +2.03 [+1.82, +2.24] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | matching | owner_changes | +52.73 [+51.75, +53.71] | ±2.00 | 0.000 | 1.000 | worse |

## s1_position_retrained  (s1, 256 test drops, overrides: alignment.csi=position)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ppo_pos | 3 | 40.78 ± 1.62 | 40.73 ± 1.63 | 814.66 ± 32.65 | 0.35 ± 0.03 | 0.00 ± 0.00 | 11.73 ± 0.94 | 17.90 ± 0.94 | 91.34 ± 17.21 | 1274.47 ± 8.60 |

## s1_test  (s1, 256 test drops, overrides: -)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ddqn5k | 5 | 26.89 ± 0.72 | 26.89 ± 0.72 | 537.78 ± 14.33 | 0.62 ± 0.01 | 0.01 ± 0.00 | 22.16 ± 0.20 | 2.55 ± 0.24 | 114.74 ± 0.49 | 1286.17 ± 0.24 |
| ddqn15k | 10 | 26.71 ± 0.31 | 26.71 ± 0.31 | 534.17 ± 6.24 | 0.62 ± 0.00 | 0.00 ± 0.00 | 22.46 ± 0.15 | 2.43 ± 0.08 | 114.43 ± 0.42 | 1286.02 ± 0.21 |
| ppo | 10 | 29.72 ± 0.78 | 29.72 ± 0.78 | 594.45 ± 15.59 | 0.62 ± 0.01 | 0.01 ± 0.00 | 24.07 ± 0.14 | 2.14 ± 0.07 | 110.01 ± 2.69 | 1283.81 ± 1.34 |
| il | 10 | 22.70 ± 0.52 | 22.70 ± 0.52 | 453.91 ± 10.36 | 0.65 ± 0.02 | 0.01 ± 0.00 | 24.31 ± 0.15 | 2.60 ± 0.10 | 92.88 ± 0.44 | 1275.24 ± 0.22 |
| hybrid | 5 | 25.95 ± 0.16 | 25.95 ± 0.16 | 519.08 ± 3.11 | 0.64 ± 0.01 | 0.01 ± 0.00 | 23.64 ± 0.12 | 3.29 ± 0.06 | 44.53 ± 3.03 | 1251.07 ± 1.51 |
| round_robin | 1 | 30.02 ± 0.68 | 30.00 ± 0.68 | 600.03 ± 13.55 | 0.42 ± 0.01 | 0.02 ± 0.00 | 14.48 ± 0.35 | 10.83 ± 0.31 | 0.00 ± 0.00 | 1228.80 ± 0.00 |
| randomNp1 | 1 | 28.91 ± 0.62 | 28.86 ± 0.62 | 577.29 ± 12.40 | 0.38 ± 0.01 | 0.01 ± 0.00 | 11.32 ± 0.33 | 6.76 ± 0.27 | 123.90 ± 0.06 | 1290.75 ± 0.03 |
| maxmin_sinr | 1 | 11.11 ± 0.49 | 11.11 ± 0.49 | 222.11 ± 9.73 | 0.57 ± 0.02 | 0.16 ± 0.01 | 3.93 ± 0.51 | 17.63 ± 0.93 | 81.96 ± 0.85 | 1269.78 ± 0.43 |
| greedy_oracle | 1 | 40.73 ± 1.04 | 40.73 ± 1.04 | 814.63 ± 20.77 | 0.55 ± 0.00 | 0.00 ± 0.00 | 22.42 ± 0.22 | 4.45 ± 0.21 | 110.14 ± 0.26 | 1283.87 ± 0.13 |
| coverage_greedy | 1 | 23.08 ± 0.48 | 23.08 ± 0.48 | 461.56 ± 9.66 | 0.66 ± 0.01 | 0.01 ± 0.01 | 24.02 ± 0.29 | 2.66 ± 0.18 | 93.91 ± 0.76 | 1275.75 ± 0.38 |
| queue_cov_greedy | 1 | 20.45 ± 0.42 | 20.45 ± 0.42 | 409.05 ± 8.44 | 0.68 ± 0.01 | 0.01 ± 0.01 | 20.66 ± 0.46 | 0.74 ± 0.10 | 110.71 ± 0.45 | 1284.16 ± 0.22 |
| rotate_cov_greedy | 1 | 18.21 ± 0.38 | 18.21 ± 0.38 | 364.27 ± 7.63 | 0.61 ± 0.01 | 0.01 ± 0.01 | 22.18 ± 0.42 | 0.94 ± 0.13 | 89.63 ± 0.77 | 1273.62 ± 0.39 |
| sticky_cov_greedy | 1 | 20.43 ± 0.36 | 20.43 ± 0.36 | 408.58 ± 7.18 | 0.73 ± 0.01 | 0.02 ± 0.01 | 23.41 ± 0.34 | 3.80 ± 0.22 | 18.67 ± 0.46 | 1238.14 ± 0.23 |
| matching | 1 | 37.03 ± 0.72 | 36.98 ± 0.72 | 739.57 ± 14.38 | 0.45 ± 0.01 | 0.00 ± 0.00 | 15.63 ± 0.33 | 7.60 ± 0.28 | 107.37 ± 0.46 | 1282.49 ± 0.23 |
| upper_ls | 1 | 42.91 ± 1.11 | 42.91 ± 1.11 | 858.18 ± 22.23 | 0.54 ± 0.00 | 0.00 ± 0.00 | 22.16 ± 0.21 | 3.96 ± 0.21 | 114.76 ± 0.21 | 1286.18 ± 0.10 |
| upper_sumrate | 1 | 60.16 ± 0.83 | 59.40 ± 0.84 | 1188.00 ± 16.77 | 0.40 ± 0.01 | 0.00 ± 0.00 | 13.05 ± 0.26 | 11.38 ± 0.25 | 115.48 ± 0.17 | 1286.54 ± 0.08 |

ST: reference minus policy on the same drops, 95% CI; Holm-corrected over the 135 tests of this file (difference and TOST families); margins: sum rate ±2 % of the reference, reliable ±0.3, owner changes ±2. Verdict = reference is better / worse / equivalent / inconclusive.

| reference | policy | metric | diff [95% CI] | margin | p diff (Holm) | p TOST (Holm) | verdict |
|---|---|---|---|---|---|---|---|
| hybrid | ddqn5k | sum_rate | -0.93 [-1.10, -0.78] | ±0.52 | 0.000 | 1.000 | worse |
| hybrid | ddqn5k | reliable | +1.48 [+1.33, +1.64] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | ddqn5k | owner_changes | -70.21 [-70.67, -69.75] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | ddqn15k | sum_rate | -0.76 [-0.90, -0.61] | ±0.52 | 0.000 | 1.000 | worse |
| hybrid | ddqn15k | reliable | +1.18 [+1.02, +1.35] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | ddqn15k | owner_changes | -69.90 [-70.37, -69.43] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | ppo | sum_rate | -3.77 [-3.97, -3.57] | ±0.52 | 0.000 | 1.000 | worse |
| hybrid | ppo | reliable | -0.43 [-0.58, -0.27] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | ppo | owner_changes | -65.48 [-65.93, -65.01] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | il | sum_rate | +3.26 [+3.08, +3.45] | ±0.52 | 0.000 | 1.000 | better |
| hybrid | il | reliable | -0.67 [-0.77, -0.57] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | il | owner_changes | -48.34 [-48.97, -47.75] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | round_robin | sum_rate | -4.07 [-4.36, -3.77] | ±0.52 | 0.000 | 1.000 | worse |
| hybrid | round_robin | reliable | +9.16 [+8.90, +9.43] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | round_robin | owner_changes | +44.53 [+44.07, +45.01] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | randomNp1 | sum_rate | -2.96 [-3.20, -2.72] | ±0.52 | 0.000 | 1.000 | worse |
| hybrid | randomNp1 | reliable | +12.32 [+12.06, +12.58] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | randomNp1 | owner_changes | -79.37 [-79.84, -78.89] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | maxmin_sinr | sum_rate | +14.85 [+14.44, +15.27] | ±0.52 | 0.000 | 1.000 | better |
| hybrid | maxmin_sinr | reliable | +19.70 [+19.25, +20.11] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | maxmin_sinr | owner_changes | -37.43 [-38.29, -36.45] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | greedy_oracle | sum_rate | -14.78 [-15.34, -14.23] | ±0.52 | 0.000 | 1.000 | worse |
| hybrid | greedy_oracle | reliable | +1.22 [+1.04, +1.40] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | greedy_oracle | owner_changes | -65.61 [-66.11, -65.09] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | coverage_greedy | sum_rate | +2.88 [+2.67, +3.10] | ±0.52 | 0.000 | 1.000 | better |
| hybrid | coverage_greedy | reliable | -0.39 [-0.50, -0.27] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | coverage_greedy | owner_changes | -49.38 [-50.03, -48.73] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | queue_cov_greedy | sum_rate | +5.50 [+5.25, +5.75] | ±0.52 | 0.000 | 1.000 | better |
| hybrid | queue_cov_greedy | reliable | +2.98 [+2.69, +3.26] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | queue_cov_greedy | owner_changes | -66.18 [-66.63, -65.74] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | rotate_cov_greedy | sum_rate | +7.74 [+7.43, +8.05] | ±0.52 | 0.000 | 1.000 | better |
| hybrid | rotate_cov_greedy | reliable | +1.45 [+1.16, +1.74] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | rotate_cov_greedy | owner_changes | -45.10 [-45.80, -44.37] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | sticky_cov_greedy | sum_rate | +5.53 [+5.23, +5.83] | ±0.52 | 0.000 | 1.000 | better |
| hybrid | sticky_cov_greedy | reliable | +0.23 [+0.05, +0.42] | ±0.30 | 0.093 | 1.000 | inconclusive |
| hybrid | sticky_cov_greedy | owner_changes | +25.86 [+25.20, +26.53] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | matching | sum_rate | -11.08 [-11.39, -10.76] | ±0.52 | 0.000 | 1.000 | worse |
| hybrid | matching | reliable | +8.01 [+7.73, +8.29] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | matching | owner_changes | -62.84 [-63.40, -62.28] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | upper_ls | sum_rate | -16.96 [-17.59, -16.32] | ±0.52 | 0.000 | 1.000 | worse |
| hybrid | upper_ls | reliable | +1.47 [+1.29, +1.66] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | upper_ls | owner_changes | -70.23 [-70.75, -69.70] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | upper_sumrate | sum_rate | -34.20 [-34.63, -33.76] | ±0.52 | 0.000 | 1.000 | worse |
| hybrid | upper_sumrate | reliable | +10.58 [+10.36, +10.81] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | upper_sumrate | owner_changes | -70.95 [-71.44, -70.45] | ±2.00 | 0.000 | 1.000 | better |
| ppo | ddqn5k | sum_rate | +2.83 [+2.66, +3.01] | ±0.59 | 0.000 | 1.000 | better |
| ppo | ddqn5k | reliable | +1.91 [+1.77, +2.04] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ddqn5k | owner_changes | -4.73 [-4.89, -4.57] | ±2.00 | 0.000 | 1.000 | better |
| ppo | ddqn15k | sum_rate | +3.01 [+2.87, +3.16] | ±0.59 | 0.000 | 1.000 | better |
| ppo | ddqn15k | reliable | +1.61 [+1.48, +1.73] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ddqn15k | owner_changes | -4.42 [-4.57, -4.28] | ±2.00 | 0.000 | 1.000 | better |
| ppo | il | sum_rate | +7.03 [+6.70, +7.34] | ±0.59 | 0.000 | 1.000 | better |
| ppo | il | reliable | -0.24 [-0.40, -0.08] | ±0.30 | 0.032 | 1.000 | worse |
| ppo | il | owner_changes | +17.14 [+16.48, +17.80] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | hybrid | sum_rate | +3.77 [+3.57, +3.97] | ±0.59 | 0.000 | 1.000 | better |
| ppo | hybrid | reliable | +0.43 [+0.27, +0.58] | ±0.30 | 0.000 | 1.000 | better |
| ppo | hybrid | owner_changes | +65.48 [+65.01, +65.93] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | round_robin | sum_rate | -0.30 [-0.61, +0.02] | ±0.59 | 0.287 | 1.000 | inconclusive |
| ppo | round_robin | reliable | +9.59 [+9.29, +9.89] | ±0.30 | 0.000 | 1.000 | better |
| ppo | round_robin | owner_changes | +110.01 [+109.86, +110.16] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | randomNp1 | sum_rate | +0.81 [+0.52, +1.10] | ±0.59 | 0.000 | 1.000 | better |
| ppo | randomNp1 | reliable | +12.75 [+12.44, +13.07] | ±0.30 | 0.000 | 1.000 | better |
| ppo | randomNp1 | owner_changes | -13.89 [-14.05, -13.74] | ±2.00 | 0.000 | 1.000 | better |
| ppo | maxmin_sinr | sum_rate | +18.62 [+18.05, +19.16] | ±0.59 | 0.000 | 1.000 | better |
| ppo | maxmin_sinr | reliable | +20.14 [+19.66, +20.56] | ±0.30 | 0.000 | 1.000 | better |
| ppo | maxmin_sinr | owner_changes | +28.05 [+27.25, +28.93] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | sum_rate | -11.01 [-11.48, -10.57] | ±0.59 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | reliable | +1.65 [+1.46, +1.83] | ±0.30 | 0.000 | 1.000 | better |
| ppo | greedy_oracle | owner_changes | -0.13 [-0.38, +0.11] | ±2.00 | 0.885 | 0.000 | equivalent |
| ppo | coverage_greedy | sum_rate | +6.64 [+6.31, +6.98] | ±0.59 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | reliable | +0.05 [-0.13, +0.22] | ±0.30 | 1.000 | 0.339 | inconclusive |
| ppo | coverage_greedy | owner_changes | +16.10 [+15.39, +16.82] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | queue_cov_greedy | sum_rate | +9.27 [+8.88, +9.65] | ±0.59 | 0.000 | 1.000 | better |
| ppo | queue_cov_greedy | reliable | +3.41 [+3.14, +3.68] | ±0.30 | 0.000 | 1.000 | better |
| ppo | queue_cov_greedy | owner_changes | -0.70 [-1.14, -0.25] | ±2.00 | 0.022 | 0.000 | better |
| ppo | rotate_cov_greedy | sum_rate | +11.51 [+11.05, +11.96] | ±0.59 | 0.000 | 1.000 | better |
| ppo | rotate_cov_greedy | reliable | +1.89 [+1.60, +2.16] | ±0.30 | 0.000 | 1.000 | better |
| ppo | rotate_cov_greedy | owner_changes | +20.38 [+19.63, +21.12] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | sum_rate | +9.29 [+8.86, +9.73] | ±0.59 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | reliable | +0.66 [+0.45, +0.88] | ±0.30 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | owner_changes | +91.34 [+90.88, +91.81] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | matching | sum_rate | -7.31 [-7.60, -7.02] | ±0.59 | 0.000 | 1.000 | worse |
| ppo | matching | reliable | +8.44 [+8.12, +8.75] | ±0.30 | 0.000 | 1.000 | better |
| ppo | matching | owner_changes | +2.64 [+2.20, +3.08] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | upper_ls | sum_rate | -13.19 [-13.71, -12.68] | ±0.59 | 0.000 | 1.000 | worse |
| ppo | upper_ls | reliable | +1.91 [+1.68, +2.11] | ±0.30 | 0.000 | 1.000 | better |
| ppo | upper_ls | owner_changes | -4.75 [-4.96, -4.54] | ±2.00 | 0.000 | 1.000 | better |
| ppo | upper_sumrate | sum_rate | -30.44 [-30.82, -30.05] | ±0.59 | 0.000 | 1.000 | worse |
| ppo | upper_sumrate | reliable | +11.01 [+10.74, +11.28] | ±0.30 | 0.000 | 1.000 | better |
| ppo | upper_sumrate | owner_changes | -5.47 [-5.66, -5.28] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | ddqn5k | sum_rate | -0.18 [-0.26, -0.10] | ±0.53 | 0.000 | 0.000 | worse |
| ddqn15k | ddqn5k | reliable | +0.30 [+0.23, +0.37] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | ddqn5k | owner_changes | -0.31 [-0.41, -0.20] | ±2.00 | 0.000 | 0.000 | better |
| ddqn15k | ppo | sum_rate | -3.01 [-3.16, -2.87] | ±0.53 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | reliable | -1.61 [-1.73, -1.48] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | owner_changes | +4.42 [+4.28, +4.57] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | il | sum_rate | +4.01 [+3.79, +4.24] | ±0.53 | 0.000 | 1.000 | better |
| ddqn15k | il | reliable | -1.84 [-2.02, -1.68] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | il | owner_changes | +21.56 [+20.95, +22.17] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | hybrid | sum_rate | +0.76 [+0.61, +0.90] | ±0.53 | 0.000 | 1.000 | better |
| ddqn15k | hybrid | reliable | -1.18 [-1.35, -1.02] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | hybrid | owner_changes | +69.90 [+69.43, +70.37] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | round_robin | sum_rate | -3.31 [-3.57, -3.05] | ±0.53 | 0.000 | 1.000 | worse |
| ddqn15k | round_robin | reliable | +7.99 [+7.72, +8.25] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | round_robin | owner_changes | +114.43 [+114.30, +114.58] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | randomNp1 | sum_rate | -2.21 [-2.43, -1.99] | ±0.53 | 0.000 | 1.000 | worse |
| ddqn15k | randomNp1 | reliable | +11.14 [+10.86, +11.43] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | randomNp1 | owner_changes | -9.47 [-9.62, -9.32] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | maxmin_sinr | sum_rate | +15.60 [+15.12, +16.08] | ±0.53 | 0.000 | 1.000 | better |
| ddqn15k | maxmin_sinr | reliable | +18.53 [+18.04, +18.98] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | maxmin_sinr | owner_changes | +32.48 [+31.67, +33.36] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | sum_rate | -14.02 [-14.54, -13.50] | ±0.53 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | reliable | +0.04 [-0.16, +0.24] | ±0.30 | 1.000 | 0.881 | inconclusive |
| ddqn15k | greedy_oracle | owner_changes | +4.29 [+4.07, +4.52] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | sum_rate | +3.63 [+3.36, +3.91] | ±0.53 | 0.000 | 1.000 | better |
| ddqn15k | coverage_greedy | reliable | -1.56 [-1.75, -1.39] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | owner_changes | +20.52 [+19.85, +21.21] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | queue_cov_greedy | sum_rate | +6.26 [+5.94, +6.57] | ±0.53 | 0.000 | 1.000 | better |
| ddqn15k | queue_cov_greedy | reliable | +1.80 [+1.55, +2.05] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | queue_cov_greedy | owner_changes | +3.72 [+3.30, +4.16] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | rotate_cov_greedy | sum_rate | +8.50 [+8.14, +8.86] | ±0.53 | 0.000 | 1.000 | better |
| ddqn15k | rotate_cov_greedy | reliable | +0.28 [-0.02, +0.57] | ±0.30 | 0.287 | 1.000 | inconclusive |
| ddqn15k | rotate_cov_greedy | owner_changes | +24.80 [+24.06, +25.54] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | sum_rate | +6.28 [+5.92, +6.65] | ±0.53 | 0.000 | 1.000 | better |
| ddqn15k | sticky_cov_greedy | reliable | -0.94 [-1.16, -0.73] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | owner_changes | +95.76 [+95.33, +96.20] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | matching | sum_rate | -10.32 [-10.60, -10.05] | ±0.53 | 0.000 | 1.000 | worse |
| ddqn15k | matching | reliable | +6.83 [+6.55, +7.11] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | matching | owner_changes | +7.06 [+6.59, +7.55] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | upper_ls | sum_rate | -16.20 [-16.79, -15.60] | ±0.53 | 0.000 | 1.000 | worse |
| ddqn15k | upper_ls | reliable | +0.30 [+0.07, +0.52] | ±0.30 | 0.072 | 1.000 | inconclusive |
| ddqn15k | upper_ls | owner_changes | -0.32 [-0.53, -0.12] | ±2.00 | 0.022 | 0.000 | better |
| ddqn15k | upper_sumrate | sum_rate | -33.45 [-33.83, -33.06] | ±0.53 | 0.000 | 1.000 | worse |
| ddqn15k | upper_sumrate | reliable | +9.41 [+9.15, +9.66] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | upper_sumrate | owner_changes | -1.05 [-1.23, -0.86] | ±2.00 | 0.000 | 0.000 | better |

## s2_costsweep  (s2, 256 test drops, overrides: -)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ppo_wx0 | 3 | 30.76 ± 1.91 | 30.76 ± 1.91 | 615.13 ± 38.10 | 0.61 ± 0.01 | 0.01 ± 0.01 | 23.94 ± 0.13 | 2.32 ± 0.33 | 110.81 ± 4.16 | 1284.21 ± 2.08 |
| ppo_wx0p25 | 3 | 27.17 ± 1.26 | 27.17 ± 1.26 | 543.39 ± 25.27 | 0.66 ± 0.04 | 0.01 ± 0.00 | 23.39 ± 0.95 | 2.85 ± 0.25 | 35.06 ± 10.93 | 1246.33 ± 5.47 |
| ppo_wx1 | 3 | 24.02 ± 1.76 | 24.02 ± 1.76 | 480.43 ± 35.30 | 0.71 ± 0.03 | 0.00 ± 0.01 | 23.25 ± 0.45 | 2.90 ± 0.79 | 42.00 ± 9.99 | 1249.80 ± 4.99 |
| ppo_wx2 | 3 | 24.09 ± 1.66 | 24.09 ± 1.66 | 481.89 ± 33.22 | 0.73 ± 0.04 | 0.01 ± 0.01 | 22.94 ± 0.78 | 2.86 ± 0.85 | 31.85 ± 11.97 | 1244.72 ± 5.99 |
| greedy_sw0p25 | 1 | 39.43 ± 1.02 | 39.43 ± 1.02 | 788.59 ± 20.48 | 0.55 ± 0.00 | 0.00 ± 0.00 | 22.40 ± 0.22 | 4.61 ± 0.21 | 77.24 ± 0.49 | 1267.42 ± 0.24 |
| greedy_sw0p5 | 1 | 37.65 ± 0.98 | 37.65 ± 0.98 | 753.01 ± 19.63 | 0.55 ± 0.00 | 0.00 ± 0.00 | 22.50 ± 0.23 | 4.96 ± 0.21 | 51.20 ± 0.55 | 1254.40 ± 0.28 |
| greedy_sw1 | 1 | 34.66 ± 0.92 | 34.66 ± 0.92 | 693.18 ± 18.47 | 0.57 ± 0.00 | 0.00 ± 0.00 | 22.04 ± 0.24 | 5.37 ± 0.22 | 24.81 ± 0.42 | 1241.21 ± 0.21 |
| greedy_sw2 | 1 | 32.18 ± 0.88 | 32.18 ± 0.88 | 643.70 ± 17.58 | 0.58 ± 0.00 | 0.00 ± 0.00 | 20.18 ± 0.28 | 5.60 ± 0.21 | 9.30 ± 0.35 | 1233.45 ± 0.17 |
| greedy_sw4 | 1 | 31.55 ± 0.91 | 31.55 ± 0.91 | 631.05 ± 18.13 | 0.57 ± 0.00 | 0.01 ± 0.00 | 18.04 ± 0.29 | 5.75 ± 0.22 | 2.37 ± 0.16 | 1229.98 ± 0.08 |
| greedy_sw8 | 1 | 31.87 ± 0.91 | 31.87 ± 0.91 | 637.43 ± 18.25 | 0.55 ± 0.00 | 0.01 ± 0.00 | 16.46 ± 0.29 | 6.20 ± 0.22 | 0.37 ± 0.04 | 1228.98 ± 0.02 |

## s2_diagnostics  (s2, 256 test drops, overrides: -)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| diag_mlp | 1 | 23.09 ± 0.44 | 22.62 ± 0.42 | 452.50 ± 8.42 | 0.23 ± 0.00 | 0.00 ± 0.00 | 2.62 ± 0.17 | 2.38 ± 0.19 | 122.71 ± 0.21 | 1290.16 ± 0.10 |
| diag_nowarm | 1 | 28.20 ± 0.66 | 28.20 ± 0.66 | 564.06 ± 13.17 | 0.61 ± 0.00 | 0.00 ± 0.00 | 21.97 ± 0.27 | 3.77 ± 0.21 | 28.69 ± 0.70 | 1243.14 ± 0.35 |
| diag_nstep128 | 1 | 25.32 ± 0.54 | 25.32 ± 0.54 | 506.43 ± 10.70 | 0.62 ± 0.01 | 0.01 ± 0.01 | 22.20 ± 0.36 | 2.98 ± 0.20 | 109.98 ± 0.38 | 1283.79 ± 0.19 |
| diag_nstep32 | 1 | 25.44 ± 0.53 | 25.44 ± 0.53 | 508.89 ± 10.68 | 0.63 ± 0.01 | 0.01 ± 0.00 | 22.37 ± 0.35 | 2.83 ± 0.20 | 110.91 ± 0.38 | 1284.25 ± 0.19 |
| tune_ddqn_eps03 | 1 | 24.95 ± 0.60 | 24.95 ± 0.60 | 499.08 ± 12.02 | 0.63 ± 0.01 | 0.01 ± 0.01 | 22.70 ± 0.39 | 2.69 ± 0.18 | 106.96 ± 0.37 | 1282.28 ± 0.18 |
| tune_ddqn_lr1e-4 | 1 | 24.54 ± 0.59 | 24.54 ± 0.59 | 490.72 ± 11.72 | 0.64 ± 0.01 | 0.01 ± 0.01 | 22.56 ± 0.38 | 2.49 ± 0.17 | 104.50 ± 0.45 | 1281.05 ± 0.22 |
| tune_ddqn_lr5e-4 | 1 | 26.79 ± 0.59 | 26.79 ± 0.59 | 535.83 ± 11.75 | 0.61 ± 0.01 | 0.00 ± 0.00 | 22.21 ± 0.33 | 2.89 ± 0.19 | 107.36 ± 0.36 | 1282.48 ± 0.18 |
| tune_il_dag025 | 1 | 20.34 ± 0.36 | 20.34 ± 0.36 | 406.88 ± 7.25 | 0.72 ± 0.01 | 0.02 ± 0.01 | 24.20 ± 0.31 | 3.93 ± 0.23 | 18.85 ± 0.47 | 1238.22 ± 0.24 |
| tune_il_lr1e-4 | 1 | 19.97 ± 0.38 | 19.97 ± 0.38 | 399.37 ± 7.57 | 0.72 ± 0.01 | 0.02 ± 0.01 | 23.52 ± 0.45 | 4.10 ± 0.30 | 18.61 ± 0.50 | 1238.10 ± 0.25 |
| tune_il_lr5e-4 | 1 | 21.00 ± 0.39 | 21.00 ± 0.39 | 420.04 ± 7.80 | 0.72 ± 0.01 | 0.02 ± 0.01 | 24.16 ± 0.30 | 3.63 ± 0.21 | 21.95 ± 0.42 | 1239.77 ± 0.21 |
| tune_ppo_ent003 | 1 | 25.38 ± 0.56 | 25.38 ± 0.56 | 507.67 ± 11.13 | 0.72 ± 0.01 | 0.00 ± 0.00 | 23.94 ± 0.30 | 2.88 ± 0.18 | 48.38 ± 0.52 | 1252.99 ± 0.26 |
| tune_ppo_lr3e-4 | 1 | 25.36 ± 0.62 | 25.36 ± 0.62 | 507.26 ± 12.35 | 0.69 ± 0.01 | 0.01 ± 0.01 | 24.23 ± 0.29 | 2.88 ± 0.19 | 32.15 ± 0.48 | 1244.88 ± 0.24 |
| tune_ppo_lr3e-5 | 1 | 24.87 ± 0.61 | 24.87 ± 0.61 | 497.46 ± 12.20 | 0.68 ± 0.01 | 0.01 ± 0.01 | 22.86 ± 0.36 | 3.03 ± 0.19 | 19.61 ± 0.39 | 1238.61 ± 0.19 |
| ddqn5k | 5 | 25.39 ± 0.54 | 25.39 ± 0.54 | 507.75 ± 10.85 | 0.63 ± 0.01 | 0.01 ± 0.00 | 22.13 ± 0.21 | 2.67 ± 0.07 | 109.68 ± 1.70 | 1283.64 ± 0.85 |
| coverage_greedy | 1 | 23.08 ± 0.48 | 23.08 ± 0.48 | 461.56 ± 9.66 | 0.66 ± 0.01 | 0.01 ± 0.01 | 24.02 ± 0.29 | 2.66 ± 0.18 | 93.91 ± 0.76 | 1275.75 ± 0.38 |
| sticky_cov_greedy | 1 | 20.43 ± 0.36 | 20.43 ± 0.36 | 408.58 ± 7.18 | 0.73 ± 0.01 | 0.02 ± 0.01 | 23.41 ± 0.34 | 3.80 ± 0.22 | 18.67 ± 0.46 | 1238.14 ± 0.23 |
| matching | 1 | 34.55 ± 0.71 | 34.50 ± 0.71 | 690.00 ± 14.28 | 0.43 ± 0.01 | 0.00 ± 0.00 | 15.39 ± 0.34 | 8.73 ± 0.29 | 6.23 ± 0.57 | 1231.92 ± 0.28 |

## s2_extra  (s2, 256 test drops, overrides: -)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| rainbow | 10 | 27.72 ± 0.80 | 27.72 ± 0.80 | 554.36 ± 16.05 | 0.62 ± 0.01 | 0.00 ± 0.00 | 22.70 ± 0.25 | 4.01 ± 0.27 | 17.77 ± 2.07 | 1237.69 ± 1.04 |
| ppo_scratch | 10 | 28.89 ± 1.15 | 28.89 ± 1.15 | 577.72 ± 22.99 | 0.66 ± 0.02 | 0.00 ± 0.00 | 22.15 ± 0.19 | 5.13 ± 0.29 | 3.38 ± 0.62 | 1230.49 ± 0.31 |
| ppo | 10 | 25.89 ± 0.86 | 25.89 ± 0.86 | 517.88 ± 17.15 | 0.68 ± 0.01 | 0.01 ± 0.00 | 23.27 ± 0.28 | 3.20 ± 0.19 | 21.90 ± 5.96 | 1239.75 ± 2.98 |
| ddqn15k_nowarm | 5 | 27.49 ± 1.00 | 27.49 ± 1.00 | 549.84 ± 19.97 | 0.63 ± 0.05 | 0.00 ± 0.00 | 21.99 ± 0.43 | 3.97 ± 0.66 | 26.53 ± 12.42 | 1242.07 ± 6.21 |
| greedy_oracle | 1 | 40.73 ± 1.04 | 40.73 ± 1.04 | 814.63 ± 20.77 | 0.55 ± 0.00 | 0.00 ± 0.00 | 22.42 ± 0.22 | 4.45 ± 0.21 | 110.14 ± 0.26 | 1283.87 ± 0.13 |
| coverage_greedy | 1 | 23.08 ± 0.48 | 23.08 ± 0.48 | 461.56 ± 9.66 | 0.66 ± 0.01 | 0.01 ± 0.01 | 24.02 ± 0.29 | 2.66 ± 0.18 | 93.91 ± 0.76 | 1275.75 ± 0.38 |
| sticky_cov_greedy | 1 | 20.43 ± 0.36 | 20.43 ± 0.36 | 408.58 ± 7.18 | 0.73 ± 0.01 | 0.02 ± 0.01 | 23.41 ± 0.34 | 3.80 ± 0.22 | 18.67 ± 0.46 | 1238.14 ± 0.23 |
| matching | 1 | 34.55 ± 0.71 | 34.50 ± 0.71 | 690.00 ± 14.28 | 0.43 ± 0.01 | 0.00 ± 0.00 | 15.39 ± 0.34 | 8.73 ± 0.29 | 6.23 ± 0.57 | 1231.92 ± 0.28 |

ST: reference minus policy on the same drops, 95% CI; Holm-corrected over the 84 tests of this file (difference and TOST families); margins: sum rate ±2 % of the reference, reliable ±0.3, owner changes ±2. Verdict = reference is better / worse / equivalent / inconclusive.

| reference | policy | metric | diff [95% CI] | margin | p diff (Holm) | p TOST (Holm) | verdict |
|---|---|---|---|---|---|---|---|
| ppo | rainbow | sum_rate | -1.82 [-1.96, -1.69] | ±0.52 | 0.000 | 1.000 | worse |
| ppo | rainbow | reliable | +0.57 [+0.47, +0.66] | ±0.30 | 0.000 | 1.000 | better |
| ppo | rainbow | owner_changes | +4.13 [+3.64, +4.59] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | ppo_scratch | sum_rate | -2.99 [-3.17, -2.81] | ±0.52 | 0.000 | 1.000 | worse |
| ppo | ppo_scratch | reliable | +1.12 [+0.98, +1.24] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ppo_scratch | owner_changes | +18.53 [+18.24, +18.82] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | ddqn15k_nowarm | sum_rate | -1.60 [-1.74, -1.45] | ±0.52 | 0.000 | 1.000 | worse |
| ppo | ddqn15k_nowarm | reliable | +1.28 [+1.16, +1.39] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ddqn15k_nowarm | owner_changes | -4.63 [-5.11, -4.17] | ±2.00 | 0.000 | 1.000 | better |
| ppo | greedy_oracle | sum_rate | -14.84 [-15.37, -14.31] | ±0.52 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | reliable | +0.85 [+0.64, +1.05] | ±0.30 | 0.000 | 1.000 | better |
| ppo | greedy_oracle | owner_changes | -88.24 [-88.60, -87.87] | ±2.00 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | sum_rate | +2.82 [+2.56, +3.09] | ±0.52 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | reliable | -0.76 [-0.94, -0.60] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | owner_changes | -72.01 [-72.76, -71.25] | ±2.00 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | sum_rate | +5.46 [+5.12, +5.82] | ±0.52 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | reliable | -0.14 [-0.33, +0.05] | ±0.30 | 0.159 | 1.000 | inconclusive |
| ppo | sticky_cov_greedy | owner_changes | +3.23 [+2.68, +3.76] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | matching | sum_rate | -8.65 [-8.95, -8.37] | ±0.52 | 0.000 | 1.000 | worse |
| ppo | matching | reliable | +7.88 [+7.60, +8.16] | ±0.30 | 0.000 | 1.000 | better |
| ppo | matching | owner_changes | +15.67 [+15.02, +16.33] | ±2.00 | 0.000 | 1.000 | worse |
| ppo_scratch | rainbow | sum_rate | +1.17 [+1.03, +1.31] | ±0.58 | 0.000 | 1.000 | better |
| ppo_scratch | rainbow | reliable | -0.55 [-0.63, -0.47] | ±0.30 | 0.000 | 1.000 | worse |
| ppo_scratch | rainbow | owner_changes | -14.40 [-14.86, -13.97] | ±2.00 | 0.000 | 1.000 | better |
| ppo_scratch | ppo | sum_rate | +2.99 [+2.81, +3.17] | ±0.58 | 0.000 | 1.000 | better |
| ppo_scratch | ppo | reliable | -1.12 [-1.24, -0.98] | ±0.30 | 0.000 | 1.000 | worse |
| ppo_scratch | ppo | owner_changes | -18.53 [-18.82, -18.24] | ±2.00 | 0.000 | 1.000 | better |
| ppo_scratch | ddqn15k_nowarm | sum_rate | +1.39 [+1.27, +1.52] | ±0.58 | 0.000 | 1.000 | better |
| ppo_scratch | ddqn15k_nowarm | reliable | +0.16 [+0.07, +0.25] | ±0.30 | 0.002 | 0.073 | better |
| ppo_scratch | ddqn15k_nowarm | owner_changes | -23.16 [-23.64, -22.70] | ±2.00 | 0.000 | 1.000 | better |
| ppo_scratch | greedy_oracle | sum_rate | -11.85 [-12.38, -11.31] | ±0.58 | 0.000 | 1.000 | worse |
| ppo_scratch | greedy_oracle | reliable | -0.27 [-0.45, -0.09] | ±0.30 | 0.008 | 1.000 | worse |
| ppo_scratch | greedy_oracle | owner_changes | -106.77 [-107.07, -106.47] | ±2.00 | 0.000 | 1.000 | better |
| ppo_scratch | coverage_greedy | sum_rate | +5.81 [+5.53, +6.09] | ±0.58 | 0.000 | 1.000 | better |
| ppo_scratch | coverage_greedy | reliable | -1.88 [-2.03, -1.72] | ±0.30 | 0.000 | 1.000 | worse |
| ppo_scratch | coverage_greedy | owner_changes | -90.53 [-91.27, -89.78] | ±2.00 | 0.000 | 1.000 | better |
| ppo_scratch | sticky_cov_greedy | sum_rate | +8.46 [+8.13, +8.79] | ±0.58 | 0.000 | 1.000 | better |
| ppo_scratch | sticky_cov_greedy | reliable | -1.26 [-1.46, -1.06] | ±0.30 | 0.000 | 1.000 | worse |
| ppo_scratch | sticky_cov_greedy | owner_changes | -15.30 [-15.80, -14.79] | ±2.00 | 0.000 | 1.000 | better |
| ppo_scratch | matching | sum_rate | -5.66 [-5.99, -5.34] | ±0.58 | 0.000 | 1.000 | worse |
| ppo_scratch | matching | reliable | +6.76 [+6.48, +7.03] | ±0.30 | 0.000 | 1.000 | better |
| ppo_scratch | matching | owner_changes | -2.86 [-3.44, -2.32] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | ppo_scratch | sum_rate | -1.17 [-1.31, -1.03] | ±0.55 | 0.000 | 1.000 | worse |
| rainbow | ppo_scratch | reliable | +0.55 [+0.47, +0.63] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | ppo_scratch | owner_changes | +14.40 [+13.97, +14.86] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | ppo | sum_rate | +1.82 [+1.69, +1.96] | ±0.55 | 0.000 | 1.000 | better |
| rainbow | ppo | reliable | -0.57 [-0.66, -0.47] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | ppo | owner_changes | -4.13 [-4.59, -3.64] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | ddqn15k_nowarm | sum_rate | +0.23 [+0.10, +0.35] | ±0.55 | 0.002 | 0.000 | better |
| rainbow | ddqn15k_nowarm | reliable | +0.71 [+0.63, +0.80] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | ddqn15k_nowarm | owner_changes | -8.76 [-9.13, -8.39] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | greedy_oracle | sum_rate | -13.01 [-13.51, -12.51] | ±0.55 | 0.000 | 1.000 | worse |
| rainbow | greedy_oracle | reliable | +0.28 [+0.11, +0.45] | ±0.30 | 0.004 | 1.000 | better |
| rainbow | greedy_oracle | owner_changes | -92.37 [-92.90, -91.80] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | coverage_greedy | sum_rate | +4.64 [+4.34, +4.95] | ±0.55 | 0.000 | 1.000 | better |
| rainbow | coverage_greedy | reliable | -1.32 [-1.48, -1.18] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | coverage_greedy | owner_changes | -76.13 [-76.72, -75.55] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | sticky_cov_greedy | sum_rate | +7.29 [+6.92, +7.67] | ±0.55 | 0.000 | 1.000 | better |
| rainbow | sticky_cov_greedy | reliable | -0.71 [-0.90, -0.52] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | sticky_cov_greedy | owner_changes | -0.90 [-1.58, -0.21] | ±2.00 | 0.023 | 0.076 | better |
| rainbow | matching | sum_rate | -6.83 [-7.12, -6.54] | ±0.55 | 0.000 | 1.000 | worse |
| rainbow | matching | reliable | +7.31 [+7.04, +7.58] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | matching | owner_changes | +11.54 [+10.98, +12.15] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | rainbow | sum_rate | -0.23 [-0.35, -0.10] | ±0.55 | 0.002 | 0.000 | worse |
| ddqn15k_nowarm | rainbow | reliable | -0.71 [-0.80, -0.63] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | rainbow | owner_changes | +8.76 [+8.39, +9.13] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | ppo_scratch | sum_rate | -1.39 [-1.52, -1.27] | ±0.55 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | ppo_scratch | reliable | -0.16 [-0.25, -0.07] | ±0.30 | 0.002 | 0.073 | worse |
| ddqn15k_nowarm | ppo_scratch | owner_changes | +23.16 [+22.70, +23.64] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | ppo | sum_rate | +1.60 [+1.45, +1.74] | ±0.55 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ppo | reliable | -1.28 [-1.39, -1.16] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | ppo | owner_changes | +4.63 [+4.17, +5.11] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | greedy_oracle | sum_rate | -13.24 [-13.79, -12.69] | ±0.55 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | greedy_oracle | reliable | -0.43 [-0.61, -0.25] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | greedy_oracle | owner_changes | -83.61 [-84.16, -83.04] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | coverage_greedy | sum_rate | +4.41 [+4.17, +4.67] | ±0.55 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | coverage_greedy | reliable | -2.04 [-2.19, -1.89] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | coverage_greedy | owner_changes | -67.38 [-68.08, -66.65] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | sticky_cov_greedy | sum_rate | +7.06 [+6.76, +7.38] | ±0.55 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | sticky_cov_greedy | reliable | -1.42 [-1.61, -1.23] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | sticky_cov_greedy | owner_changes | +7.86 [+7.15, +8.56] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | matching | sum_rate | -7.06 [-7.34, -6.76] | ±0.55 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | matching | reliable | +6.60 [+6.33, +6.86] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | matching | owner_changes | +20.30 [+19.61, +21.01] | ±2.00 | 0.000 | 1.000 | worse |

## s2_position_only  (s2, 256 test drops, overrides: alignment.csi=position)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ddqn15k | 10 | 12.80 ± 0.78 | 12.79 ± 0.78 | 255.87 ± 15.61 | 0.29 ± 0.02 | 0.00 ± 0.00 | 8.64 ± 1.25 | 17.19 ± 0.32 | 96.39 ± 14.69 | 1276.99 ± 7.34 |
| ddqn15k_nowarm | 5 | 16.39 ± 4.33 | 16.39 ± 4.33 | 327.78 ± 86.52 | 0.29 ± 0.06 | 0.00 ± 0.00 | 9.49 ± 3.44 | 17.50 ± 0.80 | 41.03 ± 17.76 | 1249.32 ± 8.88 |
| ppo | 10 | 15.60 ± 0.46 | 15.60 ± 0.46 | 311.94 ± 9.17 | 0.35 ± 0.00 | 0.00 ± 0.00 | 11.72 ± 0.14 | 17.11 ± 0.02 | 24.85 ± 7.66 | 1241.23 ± 3.83 |
| il | 10 | 18.31 ± 1.21 | 18.31 ± 1.21 | 366.14 ± 24.29 | 0.33 ± 0.01 | 0.00 ± 0.00 | 12.04 ± 0.21 | 17.13 ± 0.03 | 23.19 ± 9.54 | 1240.40 ± 4.77 |
| hybrid | 5 | 18.33 ± 0.92 | 18.33 ± 0.92 | 366.63 ± 18.39 | 0.32 ± 0.01 | 0.00 ± 0.00 | 10.89 ± 0.65 | 17.07 ± 0.03 | 3.99 ± 1.36 | 1230.79 ± 0.68 |
| rainbow | 3 | 18.75 ± 14.07 | 18.31 ± 13.10 | 366.12 ± 261.97 | 0.27 ± 0.18 | 0.00 ± 0.00 | 8.14 ± 6.90 | 16.86 ± 0.69 | 59.04 ± 14.82 | 1258.32 ± 7.41 |
| coverage_greedy | 1 | 23.51 ± 1.00 | 23.50 ± 1.00 | 470.06 ± 19.97 | 0.30 ± 0.01 | 0.00 ± 0.00 | 12.18 ± 0.33 | 17.04 ± 0.33 | 88.67 ± 0.96 | 1273.14 ± 0.48 |
| sticky_cov_greedy | 1 | 19.74 ± 0.80 | 19.74 ± 0.80 | 394.85 ± 16.05 | 0.33 ± 0.01 | 0.00 ± 0.00 | 12.21 ± 0.33 | 17.11 ± 0.33 | 10.64 ± 0.46 | 1234.12 ± 0.23 |
| greedy_oracle | 1 | 31.80 ± 1.01 | 31.76 ± 1.01 | 635.12 ± 20.12 | 0.28 ± 0.01 | 0.00 ± 0.00 | 12.05 ± 0.33 | 17.02 ± 0.33 | 105.89 ± 0.34 | 1281.75 ± 0.17 |
| matching | 1 | 20.82 ± 0.83 | 20.73 ± 0.82 | 414.69 ± 16.45 | 0.22 ± 0.01 | 0.00 ± 0.00 | 7.00 ± 0.30 | 18.23 ± 0.35 | 2.95 ± 0.15 | 1230.28 ± 0.08 |

ST: reference minus policy on the same drops, 95% CI; Holm-corrected over the 135 tests of this file (difference and TOST families); margins: sum rate ±2 % of the reference, reliable ±0.3, owner changes ±2. Verdict = reference is better / worse / equivalent / inconclusive.

| reference | policy | metric | diff [95% CI] | margin | p diff (Holm) | p TOST (Holm) | verdict |
|---|---|---|---|---|---|---|---|
| hybrid | ddqn15k | sum_rate | +5.53 [+5.15, +5.92] | ±0.37 | 0.000 | 1.000 | better |
| hybrid | ddqn15k | reliable | +2.24 [+2.09, +2.39] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | ddqn15k | owner_changes | -92.40 [-92.94, -91.84] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | ddqn15k_nowarm | sum_rate | +1.94 [+1.54, +2.35] | ±0.37 | 0.000 | 1.000 | better |
| hybrid | ddqn15k_nowarm | reliable | +1.39 [+1.24, +1.55] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | ddqn15k_nowarm | owner_changes | -37.05 [-37.65, -36.43] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | ppo | sum_rate | +2.73 [+2.46, +3.02] | ±0.37 | 0.000 | 1.000 | better |
| hybrid | ppo | reliable | -0.84 [-0.94, -0.74] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | ppo | owner_changes | -20.87 [-21.14, -20.59] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | il | sum_rate | +0.02 [-0.23, +0.28] | ±0.37 | 0.858 | 0.511 | inconclusive |
| hybrid | il | reliable | -1.15 [-1.28, -1.03] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | il | owner_changes | -19.20 [-19.62, -18.78] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | rainbow | sum_rate | -0.42 [-0.82, -0.02] | ±0.37 | 0.107 | 1.000 | inconclusive |
| hybrid | rainbow | reliable | +2.74 [+2.55, +2.95] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | rainbow | owner_changes | -55.05 [-56.19, -53.87] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | coverage_greedy | sum_rate | -5.18 [-5.58, -4.79] | ±0.37 | 0.000 | 1.000 | worse |
| hybrid | coverage_greedy | reliable | -1.30 [-1.43, -1.17] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | coverage_greedy | owner_changes | -84.68 [-85.64, -83.75] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | sticky_cov_greedy | sum_rate | -1.41 [-1.65, -1.18] | ±0.37 | 0.000 | 1.000 | worse |
| hybrid | sticky_cov_greedy | reliable | -1.32 [-1.46, -1.18] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | sticky_cov_greedy | owner_changes | -6.65 [-7.14, -6.18] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | greedy_oracle | sum_rate | -13.47 [-14.00, -12.94] | ±0.37 | 0.000 | 1.000 | worse |
| hybrid | greedy_oracle | reliable | -1.17 [-1.32, -1.01] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | greedy_oracle | owner_changes | -101.90 [-102.24, -101.56] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | matching | sum_rate | -2.48 [-2.98, -2.00] | ±0.37 | 0.000 | 1.000 | worse |
| hybrid | matching | reliable | +3.89 [+3.65, +4.13] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | matching | owner_changes | +1.03 [+0.86, +1.22] | ±2.00 | 0.000 | 0.000 | worse |
| ppo | ddqn15k | sum_rate | +2.80 [+2.61, +2.99] | ±0.31 | 0.000 | 1.000 | better |
| ppo | ddqn15k | reliable | +3.08 [+2.93, +3.22] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ddqn15k | owner_changes | -71.53 [-72.23, -70.85] | ±2.00 | 0.000 | 1.000 | better |
| ppo | ddqn15k_nowarm | sum_rate | -0.79 [-1.03, -0.55] | ±0.31 | 0.000 | 1.000 | worse |
| ppo | ddqn15k_nowarm | reliable | +2.23 [+2.08, +2.39] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ddqn15k_nowarm | owner_changes | -16.18 [-16.89, -15.46] | ±2.00 | 0.000 | 1.000 | better |
| ppo | il | sum_rate | -2.71 [-2.91, -2.50] | ±0.31 | 0.000 | 1.000 | worse |
| ppo | il | reliable | -0.32 [-0.41, -0.23] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | il | owner_changes | +1.66 [+1.26, +2.05] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | hybrid | sum_rate | -2.73 [-3.02, -2.46] | ±0.31 | 0.000 | 1.000 | worse |
| ppo | hybrid | reliable | +0.84 [+0.74, +0.94] | ±0.30 | 0.000 | 1.000 | better |
| ppo | hybrid | owner_changes | +20.87 [+20.59, +21.14] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | rainbow | sum_rate | -3.16 [-3.44, -2.87] | ±0.31 | 0.000 | 1.000 | worse |
| ppo | rainbow | reliable | +3.58 [+3.39, +3.78] | ±0.30 | 0.000 | 1.000 | better |
| ppo | rainbow | owner_changes | -34.19 [-35.35, -32.98] | ±2.00 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | sum_rate | -7.91 [-8.45, -7.38] | ±0.31 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | reliable | -0.46 [-0.57, -0.36] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | owner_changes | -63.82 [-64.80, -62.89] | ±2.00 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | sum_rate | -4.15 [-4.53, -3.76] | ±0.31 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | reliable | -0.49 [-0.60, -0.37] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | owner_changes | +14.21 [+13.62, +14.78] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | sum_rate | -16.20 [-16.79, -15.61] | ±0.31 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | reliable | -0.33 [-0.46, -0.20] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | owner_changes | -81.04 [-81.47, -80.62] | ±2.00 | 0.000 | 1.000 | better |
| ppo | matching | sum_rate | -5.22 [-5.68, -4.76] | ±0.31 | 0.000 | 1.000 | worse |
| ppo | matching | reliable | +4.73 [+4.48, +4.97] | ±0.30 | 0.000 | 1.000 | better |
| ppo | matching | owner_changes | +21.90 [+21.57, +22.24] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | ddqn15k | sum_rate | +5.96 [+5.67, +6.25] | ±0.38 | 0.000 | 1.000 | better |
| rainbow | ddqn15k | reliable | -0.50 [-0.71, -0.30] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | ddqn15k | owner_changes | -37.35 [-38.57, -36.15] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | ddqn15k_nowarm | sum_rate | +2.36 [+2.09, +2.65] | ±0.38 | 0.000 | 1.000 | better |
| rainbow | ddqn15k_nowarm | reliable | -1.35 [-1.51, -1.19] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | ddqn15k_nowarm | owner_changes | +18.00 [+16.84, +19.17] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | ppo | sum_rate | +3.16 [+2.87, +3.44] | ±0.38 | 0.000 | 1.000 | better |
| rainbow | ppo | reliable | -3.58 [-3.78, -3.39] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | ppo | owner_changes | +34.19 [+32.98, +35.35] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | il | sum_rate | +0.44 [+0.12, +0.77] | ±0.38 | 0.032 | 1.000 | better |
| rainbow | il | reliable | -3.90 [-4.09, -3.72] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | il | owner_changes | +35.85 [+34.52, +37.14] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | hybrid | sum_rate | +0.42 [+0.02, +0.82] | ±0.38 | 0.107 | 1.000 | inconclusive |
| rainbow | hybrid | reliable | -2.74 [-2.95, -2.55] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | hybrid | owner_changes | +55.05 [+53.87, +56.19] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | coverage_greedy | sum_rate | -4.76 [-5.37, -4.13] | ±0.38 | 0.000 | 1.000 | worse |
| rainbow | coverage_greedy | reliable | -4.04 [-4.24, -3.85] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | coverage_greedy | owner_changes | -29.63 [-31.24, -28.08] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | sticky_cov_greedy | sum_rate | -0.99 [-1.47, -0.52] | ±0.38 | 0.000 | 1.000 | worse |
| rainbow | sticky_cov_greedy | reliable | -4.07 [-4.26, -3.87] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | sticky_cov_greedy | owner_changes | +48.40 [+47.23, +49.51] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | greedy_oracle | sum_rate | -13.05 [-13.61, -12.46] | ±0.38 | 0.000 | 1.000 | worse |
| rainbow | greedy_oracle | reliable | -3.91 [-4.11, -3.72] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | greedy_oracle | owner_changes | -46.85 [-48.08, -45.70] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | matching | sum_rate | -2.06 [-2.55, -1.57] | ±0.38 | 0.000 | 1.000 | worse |
| rainbow | matching | reliable | +1.14 [+0.91, +1.38] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | matching | owner_changes | +56.09 [+54.85, +57.27] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | ddqn15k | sum_rate | +3.59 [+3.45, +3.73] | ±0.33 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ddqn15k | reliable | +0.85 [+0.68, +1.01] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ddqn15k | owner_changes | -55.35 [-56.05, -54.65] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ppo | sum_rate | +0.79 [+0.55, +1.03] | ±0.33 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ppo | reliable | -2.23 [-2.39, -2.08] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | ppo | owner_changes | +16.18 [+15.46, +16.89] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | il | sum_rate | -1.92 [-2.24, -1.60] | ±0.33 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | il | reliable | -2.55 [-2.67, -2.42] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | il | owner_changes | +17.84 [+16.96, +18.74] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | hybrid | sum_rate | -1.94 [-2.35, -1.54] | ±0.33 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | hybrid | reliable | -1.39 [-1.55, -1.24] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | hybrid | owner_changes | +37.05 [+36.43, +37.65] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | rainbow | sum_rate | -2.36 [-2.65, -2.09] | ±0.33 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | rainbow | reliable | +1.35 [+1.19, +1.51] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | rainbow | owner_changes | -18.00 [-19.17, -16.84] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | coverage_greedy | sum_rate | -7.12 [-7.79, -6.46] | ±0.33 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | coverage_greedy | reliable | -2.69 [-2.84, -2.55] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | coverage_greedy | owner_changes | -47.64 [-48.89, -46.43] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | sticky_cov_greedy | sum_rate | -3.35 [-3.86, -2.85] | ±0.33 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | sticky_cov_greedy | reliable | -2.72 [-2.86, -2.57] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | sticky_cov_greedy | owner_changes | +30.39 [+29.68, +31.08] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | greedy_oracle | sum_rate | -15.41 [-15.99, -14.82] | ±0.33 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | greedy_oracle | reliable | -2.56 [-2.71, -2.42] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | greedy_oracle | owner_changes | -64.86 [-65.58, -64.15] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | matching | sum_rate | -4.43 [-4.83, -4.03] | ±0.33 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | matching | reliable | +2.50 [+2.33, +2.67] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | matching | owner_changes | +38.08 [+37.42, +38.74] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | ddqn15k_nowarm | sum_rate | -3.59 [-3.73, -3.45] | ±0.26 | 0.000 | 1.000 | worse |
| ddqn15k | ddqn15k_nowarm | reliable | -0.85 [-1.01, -0.68] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | ddqn15k_nowarm | owner_changes | +55.35 [+54.65, +56.05] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | sum_rate | -2.80 [-2.99, -2.61] | ±0.26 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | reliable | -3.08 [-3.22, -2.93] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | owner_changes | +71.53 [+70.85, +72.23] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | il | sum_rate | -5.51 [-5.80, -5.22] | ±0.26 | 0.000 | 1.000 | worse |
| ddqn15k | il | reliable | -3.40 [-3.56, -3.23] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | il | owner_changes | +73.20 [+72.42, +73.99] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | hybrid | sum_rate | -5.53 [-5.92, -5.15] | ±0.26 | 0.000 | 1.000 | worse |
| ddqn15k | hybrid | reliable | -2.24 [-2.39, -2.09] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | hybrid | owner_changes | +92.40 [+91.84, +92.94] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | rainbow | sum_rate | -5.96 [-6.25, -5.67] | ±0.26 | 0.000 | 1.000 | worse |
| ddqn15k | rainbow | reliable | +0.50 [+0.30, +0.71] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | rainbow | owner_changes | +37.35 [+36.15, +38.57] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | sum_rate | -10.71 [-11.36, -10.06] | ±0.26 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | reliable | -3.54 [-3.72, -3.36] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | owner_changes | +7.71 [+6.58, +8.87] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | sum_rate | -6.95 [-7.43, -6.46] | ±0.26 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | reliable | -3.56 [-3.75, -3.37] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | owner_changes | +85.74 [+85.04, +86.42] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | sum_rate | -19.00 [-19.64, -18.36] | ±0.26 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | reliable | -3.41 [-3.60, -3.21] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | owner_changes | -9.51 [-10.05, -8.98] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | matching | sum_rate | -8.02 [-8.46, -7.57] | ±0.26 | 0.000 | 1.000 | worse |
| ddqn15k | matching | reliable | +1.65 [+1.42, +1.88] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | matching | owner_changes | +93.43 [+92.79, +94.06] | ±2.00 | 0.000 | 1.000 | worse |

## s2_position_retrained  (s2, 256 test drops, overrides: alignment.csi=position)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ppo_pos | 3 | 33.38 ± 2.95 | 33.36 ± 2.97 | 667.29 ± 59.46 | 0.36 ± 0.02 | 0.00 ± 0.00 | 12.08 ± 0.63 | 17.56 ± 0.39 | 9.39 ± 5.39 | 1233.49 ± 2.69 |

## s2_retsel  (s2, 256 test drops, overrides: -)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ppo_rs | 5 | 27.92 ± 1.39 | 27.92 ± 1.39 | 558.40 ± 27.90 | 0.62 ± 0.03 | 0.00 ± 0.00 | 21.56 ± 0.76 | 3.89 ± 0.44 | 9.48 ± 1.45 | 1233.54 ± 0.72 |
| ppo_scratch_rs | 5 | 27.16 ± 2.96 | 27.16 ± 2.96 | 543.23 ± 59.11 | 0.66 ± 0.04 | 0.01 ± 0.01 | 20.56 ± 0.79 | 4.25 ± 0.68 | 2.71 ± 0.90 | 1230.16 ± 0.45 |
| hybrid_rs | 5 | 27.08 ± 1.03 | 27.08 ± 1.03 | 541.52 ± 20.60 | 0.60 ± 0.01 | 0.00 ± 0.00 | 20.67 ± 0.75 | 4.56 ± 0.05 | 3.29 ± 0.77 | 1230.45 ± 0.38 |
| il_rs | 5 | 19.85 ± 0.70 | 19.85 ± 0.70 | 396.91 ± 13.93 | 0.73 ± 0.01 | 0.02 ± 0.00 | 23.20 ± 0.52 | 3.88 ± 0.08 | 17.62 ± 1.07 | 1237.61 ± 0.54 |
| coverage_greedy | 1 | 23.08 ± 0.48 | 23.08 ± 0.48 | 461.56 ± 9.66 | 0.66 ± 0.01 | 0.01 ± 0.01 | 24.02 ± 0.29 | 2.66 ± 0.18 | 93.91 ± 0.76 | 1275.75 ± 0.38 |
| sticky_cov_greedy | 1 | 20.43 ± 0.36 | 20.43 ± 0.36 | 408.58 ± 7.18 | 0.73 ± 0.01 | 0.02 ± 0.01 | 23.41 ± 0.34 | 3.80 ± 0.22 | 18.67 ± 0.46 | 1238.14 ± 0.23 |
| greedy_oracle | 1 | 40.73 ± 1.04 | 40.73 ± 1.04 | 814.63 ± 20.77 | 0.55 ± 0.00 | 0.00 ± 0.00 | 22.42 ± 0.22 | 4.45 ± 0.21 | 110.14 ± 0.26 | 1283.87 ± 0.13 |
| matching | 1 | 34.55 ± 0.71 | 34.50 ± 0.71 | 690.00 ± 14.28 | 0.43 ± 0.01 | 0.00 ± 0.00 | 15.39 ± 0.34 | 8.73 ± 0.29 | 6.23 ± 0.57 | 1231.92 ± 0.28 |

## s2_scoresel  (s2, 256 test drops, overrides: -)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ppo_rs | 5 | 25.83 ± 3.48 | 25.83 ± 3.48 | 516.53 ± 69.52 | 0.68 ± 0.05 | 0.00 ± 0.00 | 23.41 ± 0.78 | 3.31 ± 1.05 | 28.89 ± 28.13 | 1243.25 ± 14.06 |
| ppo_scratch_rs | 5 | 28.83 ± 2.88 | 28.83 ± 2.88 | 576.61 ± 57.56 | 0.67 ± 0.03 | 0.00 ± 0.00 | 22.18 ± 0.41 | 5.07 ± 0.51 | 3.17 ± 1.26 | 1230.39 ± 0.63 |
| hybrid_rs | 5 | 27.08 ± 0.60 | 27.08 ± 0.60 | 541.61 ± 12.00 | 0.62 ± 0.01 | 0.00 ± 0.00 | 21.30 ± 0.42 | 4.52 ± 0.06 | 4.33 ± 1.10 | 1230.96 ± 0.55 |
| il_rs | 5 | 20.42 ± 0.52 | 20.42 ± 0.52 | 408.33 ± 10.42 | 0.73 ± 0.01 | 0.02 ± 0.00 | 23.59 ± 0.14 | 3.82 ± 0.17 | 18.83 ± 0.67 | 1238.22 ± 0.34 |

## s2_test  (s2, 256 test drops, overrides: -)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ddqn5k | 5 | 25.39 ± 0.54 | 25.39 ± 0.54 | 507.75 ± 10.85 | 0.63 ± 0.01 | 0.01 ± 0.00 | 22.13 ± 0.21 | 2.67 ± 0.07 | 109.68 ± 1.70 | 1283.64 ± 0.85 |
| ddqn15k | 10 | 25.00 ± 0.24 | 25.00 ± 0.24 | 499.97 ± 4.71 | 0.63 ± 0.01 | 0.01 ± 0.00 | 22.48 ± 0.20 | 2.64 ± 0.07 | 108.27 ± 0.91 | 1282.93 ± 0.45 |
| ddqn15k_nowarm | 5 | 27.49 ± 1.00 | 27.49 ± 1.00 | 549.84 ± 19.97 | 0.63 ± 0.05 | 0.00 ± 0.00 | 21.99 ± 0.43 | 3.97 ± 0.66 | 26.53 ± 12.42 | 1242.07 ± 6.21 |
| ppo | 10 | 25.89 ± 0.86 | 25.89 ± 0.86 | 517.88 ± 17.15 | 0.68 ± 0.01 | 0.01 ± 0.00 | 23.27 ± 0.28 | 3.20 ± 0.19 | 21.90 ± 5.96 | 1239.75 ± 2.98 |
| il | 10 | 20.25 ± 0.38 | 20.24 ± 0.38 | 404.87 ± 7.67 | 0.73 ± 0.01 | 0.02 ± 0.00 | 23.78 ± 0.25 | 3.91 ± 0.10 | 19.08 ± 0.67 | 1238.34 ± 0.33 |
| hybrid | 5 | 27.08 ± 0.60 | 27.08 ± 0.60 | 541.61 ± 12.00 | 0.62 ± 0.01 | 0.00 ± 0.00 | 21.30 ± 0.42 | 4.52 ± 0.06 | 4.33 ± 1.10 | 1230.96 ± 0.55 |
| rainbow | 3 | 27.96 ± 1.86 | 27.96 ± 1.86 | 559.10 ± 37.13 | 0.62 ± 0.02 | 0.00 ± 0.00 | 22.52 ± 0.34 | 3.76 ± 0.27 | 17.95 ± 7.37 | 1237.78 ± 3.69 |
| round_robin | 1 | 30.02 ± 0.68 | 30.00 ± 0.68 | 600.03 ± 13.55 | 0.42 ± 0.01 | 0.02 ± 0.00 | 14.48 ± 0.35 | 10.83 ± 0.31 | 0.00 ± 0.00 | 1228.80 ± 0.00 |
| randomNp1 | 1 | 28.91 ± 0.62 | 28.86 ± 0.62 | 577.29 ± 12.40 | 0.38 ± 0.01 | 0.01 ± 0.00 | 11.32 ± 0.33 | 6.76 ± 0.27 | 123.90 ± 0.06 | 1290.75 ± 0.03 |
| maxmin_sinr | 1 | 11.11 ± 0.49 | 11.11 ± 0.49 | 222.11 ± 9.73 | 0.57 ± 0.02 | 0.16 ± 0.01 | 3.93 ± 0.51 | 17.63 ± 0.93 | 81.96 ± 0.85 | 1269.78 ± 0.43 |
| greedy_oracle | 1 | 40.73 ± 1.04 | 40.73 ± 1.04 | 814.63 ± 20.77 | 0.55 ± 0.00 | 0.00 ± 0.00 | 22.42 ± 0.22 | 4.45 ± 0.21 | 110.14 ± 0.26 | 1283.87 ± 0.13 |
| coverage_greedy | 1 | 23.08 ± 0.48 | 23.08 ± 0.48 | 461.56 ± 9.66 | 0.66 ± 0.01 | 0.01 ± 0.01 | 24.02 ± 0.29 | 2.66 ± 0.18 | 93.91 ± 0.76 | 1275.75 ± 0.38 |
| queue_cov_greedy | 1 | 20.45 ± 0.42 | 20.45 ± 0.42 | 409.05 ± 8.44 | 0.68 ± 0.01 | 0.01 ± 0.01 | 20.66 ± 0.46 | 0.74 ± 0.10 | 110.71 ± 0.45 | 1284.16 ± 0.22 |
| rotate_cov_greedy | 1 | 18.21 ± 0.38 | 18.21 ± 0.38 | 364.27 ± 7.63 | 0.61 ± 0.01 | 0.01 ± 0.01 | 22.18 ± 0.42 | 0.94 ± 0.13 | 89.63 ± 0.77 | 1273.62 ± 0.39 |
| sticky_cov_greedy | 1 | 20.43 ± 0.36 | 20.43 ± 0.36 | 408.58 ± 7.18 | 0.73 ± 0.01 | 0.02 ± 0.01 | 23.41 ± 0.34 | 3.80 ± 0.22 | 18.67 ± 0.46 | 1238.14 ± 0.23 |
| matching | 1 | 34.55 ± 0.71 | 34.50 ± 0.71 | 690.00 ± 14.28 | 0.43 ± 0.01 | 0.00 ± 0.00 | 15.39 ± 0.34 | 8.73 ± 0.29 | 6.23 ± 0.57 | 1231.92 ± 0.28 |
| upper_ls | 1 | 37.47 ± 1.04 | 37.47 ± 1.04 | 749.43 ± 20.86 | 0.55 ± 0.00 | 0.00 ± 0.00 | 22.30 ± 0.23 | 4.17 ± 0.21 | 34.33 ± 0.71 | 1245.96 ± 0.36 |
| upper_sumrate | 1 | 60.16 ± 0.83 | 59.40 ± 0.84 | 1188.00 ± 16.77 | 0.40 ± 0.01 | 0.00 ± 0.00 | 13.05 ± 0.26 | 11.38 ± 0.25 | 115.48 ± 0.17 | 1286.54 ± 0.08 |

ST: reference minus policy on the same drops, 95% CI; Holm-corrected over the 255 tests of this file (difference and TOST families); margins: sum rate ±2 % of the reference, reliable ±0.3, owner changes ±2. Verdict = reference is better / worse / equivalent / inconclusive.

| reference | policy | metric | diff [95% CI] | margin | p diff (Holm) | p TOST (Holm) | verdict |
|---|---|---|---|---|---|---|---|
| hybrid | ddqn5k | sum_rate | +1.69 [+1.44, +1.95] | ±0.54 | 0.000 | 1.000 | better |
| hybrid | ddqn5k | reliable | -0.84 [-1.03, -0.63] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | ddqn5k | owner_changes | -105.35 [-105.63, -105.09] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | ddqn15k | sum_rate | +2.08 [+1.83, +2.33] | ±0.54 | 0.000 | 1.000 | better |
| hybrid | ddqn15k | reliable | -1.18 [-1.37, -0.98] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | ddqn15k | owner_changes | -103.94 [-104.21, -103.68] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | ddqn15k_nowarm | sum_rate | -0.41 [-0.62, -0.19] | ±0.54 | 0.002 | 1.000 | worse |
| hybrid | ddqn15k_nowarm | reliable | -0.69 [-0.83, -0.55] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | ddqn15k_nowarm | owner_changes | -22.20 [-22.73, -21.70] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | ppo | sum_rate | +1.19 [+0.93, +1.45] | ±0.54 | 0.000 | 1.000 | better |
| hybrid | ppo | reliable | -1.97 [-2.13, -1.80] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | ppo | owner_changes | -17.57 [-17.89, -17.26] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | il | sum_rate | +6.83 [+6.53, +7.15] | ±0.54 | 0.000 | 1.000 | better |
| hybrid | il | reliable | -2.49 [-2.65, -2.32] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | il | owner_changes | -14.75 [-15.14, -14.36] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | rainbow | sum_rate | -0.87 [-1.16, -0.59] | ±0.54 | 0.000 | 1.000 | worse |
| hybrid | rainbow | reliable | -1.22 [-1.39, -1.05] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | rainbow | owner_changes | -13.63 [-14.22, -13.08] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | round_robin | sum_rate | -2.94 [-3.29, -2.60] | ±0.54 | 0.000 | 1.000 | worse |
| hybrid | round_robin | reliable | +6.82 [+6.56, +7.08] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | round_robin | owner_changes | +4.33 [+4.23, +4.43] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | randomNp1 | sum_rate | -1.83 [-2.12, -1.54] | ±0.54 | 0.000 | 1.000 | worse |
| hybrid | randomNp1 | reliable | +9.98 [+9.73, +10.24] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | randomNp1 | owner_changes | -119.58 [-119.70, -119.45] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | maxmin_sinr | sum_rate | +15.97 [+15.55, +16.40] | ±0.54 | 0.000 | 1.000 | better |
| hybrid | maxmin_sinr | reliable | +17.37 [+16.89, +17.79] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | maxmin_sinr | owner_changes | -77.63 [-78.45, -76.75] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | greedy_oracle | sum_rate | -13.65 [-14.25, -13.07] | ±0.54 | 0.000 | 1.000 | worse |
| hybrid | greedy_oracle | reliable | -1.12 [-1.31, -0.92] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | greedy_oracle | owner_changes | -105.81 [-106.08, -105.55] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | coverage_greedy | sum_rate | +4.00 [+3.75, +4.25] | ±0.54 | 0.000 | 1.000 | better |
| hybrid | coverage_greedy | reliable | -2.72 [-2.90, -2.55] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | coverage_greedy | owner_changes | -89.58 [-90.33, -88.82] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | queue_cov_greedy | sum_rate | +6.63 [+6.38, +6.88] | ±0.54 | 0.000 | 1.000 | better |
| hybrid | queue_cov_greedy | reliable | +0.64 [+0.33, +0.94] | ±0.30 | 0.001 | 1.000 | better |
| hybrid | queue_cov_greedy | owner_changes | -106.38 [-106.83, -105.93] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | rotate_cov_greedy | sum_rate | +8.87 [+8.56, +9.17] | ±0.54 | 0.000 | 1.000 | better |
| hybrid | rotate_cov_greedy | reliable | -0.88 [-1.20, -0.57] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | rotate_cov_greedy | owner_changes | -85.30 [-86.06, -84.54] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | sticky_cov_greedy | sum_rate | +6.65 [+6.37, +6.95] | ±0.54 | 0.000 | 1.000 | better |
| hybrid | sticky_cov_greedy | reliable | -2.11 [-2.31, -1.90] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | sticky_cov_greedy | owner_changes | -14.34 [-14.81, -13.87] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | matching | sum_rate | -7.47 [-7.82, -7.12] | ±0.54 | 0.000 | 1.000 | worse |
| hybrid | matching | reliable | +5.91 [+5.66, +6.16] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | matching | owner_changes | -1.91 [-2.51, -1.34] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | upper_ls | sum_rate | -10.39 [-11.01, -9.77] | ±0.54 | 0.000 | 1.000 | worse |
| hybrid | upper_ls | reliable | -1.00 [-1.20, -0.80] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | upper_ls | owner_changes | -30.00 [-30.71, -29.32] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | upper_sumrate | sum_rate | -33.08 [-33.55, -32.61] | ±0.54 | 0.000 | 1.000 | worse |
| hybrid | upper_sumrate | reliable | +8.24 [+8.05, +8.44] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | upper_sumrate | owner_changes | -111.15 [-111.36, -110.95] | ±2.00 | 0.000 | 1.000 | better |
| ppo | ddqn5k | sum_rate | +0.51 [+0.39, +0.62] | ±0.52 | 0.000 | 1.000 | better |
| ppo | ddqn5k | reliable | +1.13 [+1.01, +1.26] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ddqn5k | owner_changes | -87.78 [-88.13, -87.44] | ±2.00 | 0.000 | 1.000 | better |
| ppo | ddqn15k | sum_rate | +0.89 [+0.77, +1.02] | ±0.52 | 0.000 | 1.000 | better |
| ppo | ddqn15k | reliable | +0.79 [+0.69, +0.90] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ddqn15k | owner_changes | -86.36 [-86.69, -86.03] | ±2.00 | 0.000 | 1.000 | better |
| ppo | ddqn15k_nowarm | sum_rate | -1.60 [-1.74, -1.45] | ±0.52 | 0.000 | 1.000 | worse |
| ppo | ddqn15k_nowarm | reliable | +1.28 [+1.16, +1.39] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ddqn15k_nowarm | owner_changes | -4.63 [-5.11, -4.17] | ±2.00 | 0.000 | 1.000 | better |
| ppo | il | sum_rate | +5.65 [+5.30, +6.01] | ±0.52 | 0.000 | 1.000 | better |
| ppo | il | reliable | -0.52 [-0.68, -0.36] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | il | owner_changes | +2.82 [+2.34, +3.30] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | hybrid | sum_rate | -1.19 [-1.45, -0.93] | ±0.52 | 0.000 | 1.000 | worse |
| ppo | hybrid | reliable | +1.97 [+1.80, +2.13] | ±0.30 | 0.000 | 1.000 | better |
| ppo | hybrid | owner_changes | +17.57 [+17.26, +17.89] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | rainbow | sum_rate | -2.06 [-2.23, -1.90] | ±0.52 | 0.000 | 1.000 | worse |
| ppo | rainbow | reliable | +0.74 [+0.64, +0.85] | ±0.30 | 0.000 | 1.000 | better |
| ppo | rainbow | owner_changes | +3.95 [+3.38, +4.49] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | round_robin | sum_rate | -4.13 [-4.41, -3.85] | ±0.52 | 0.000 | 1.000 | worse |
| ppo | round_robin | reliable | +8.79 [+8.52, +9.06] | ±0.30 | 0.000 | 1.000 | better |
| ppo | round_robin | owner_changes | +21.90 [+21.58, +22.23] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | randomNp1 | sum_rate | -3.02 [-3.27, -2.78] | ±0.52 | 0.000 | 1.000 | worse |
| ppo | randomNp1 | reliable | +11.95 [+11.67, +12.22] | ±0.30 | 0.000 | 1.000 | better |
| ppo | randomNp1 | owner_changes | -102.00 [-102.34, -101.66] | ±2.00 | 0.000 | 1.000 | better |
| ppo | maxmin_sinr | sum_rate | +14.79 [+14.32, +15.26] | ±0.52 | 0.000 | 1.000 | better |
| ppo | maxmin_sinr | reliable | +19.33 [+18.86, +19.76] | ±0.30 | 0.000 | 1.000 | better |
| ppo | maxmin_sinr | owner_changes | -60.05 [-60.90, -59.13] | ±2.00 | 0.000 | 1.000 | better |
| ppo | greedy_oracle | sum_rate | -14.84 [-15.37, -14.31] | ±0.52 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | reliable | +0.85 [+0.64, +1.05] | ±0.30 | 0.000 | 1.000 | better |
| ppo | greedy_oracle | owner_changes | -88.24 [-88.60, -87.87] | ±2.00 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | sum_rate | +2.82 [+2.56, +3.09] | ±0.52 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | reliable | -0.76 [-0.94, -0.60] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | owner_changes | -72.01 [-72.76, -71.25] | ±2.00 | 0.000 | 1.000 | better |
| ppo | queue_cov_greedy | sum_rate | +5.44 [+5.14, +5.75] | ±0.52 | 0.000 | 1.000 | better |
| ppo | queue_cov_greedy | reliable | +2.61 [+2.35, +2.86] | ±0.30 | 0.000 | 1.000 | better |
| ppo | queue_cov_greedy | owner_changes | -88.81 [-89.33, -88.28] | ±2.00 | 0.000 | 1.000 | better |
| ppo | rotate_cov_greedy | sum_rate | +7.68 [+7.32, +8.05] | ±0.52 | 0.000 | 1.000 | better |
| ppo | rotate_cov_greedy | reliable | +1.08 [+0.79, +1.37] | ±0.30 | 0.000 | 1.000 | better |
| ppo | rotate_cov_greedy | owner_changes | -67.73 [-68.53, -66.94] | ±2.00 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | sum_rate | +5.46 [+5.12, +5.82] | ±0.52 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | reliable | -0.14 [-0.33, +0.05] | ±0.30 | 1.000 | 1.000 | inconclusive |
| ppo | sticky_cov_greedy | owner_changes | +3.23 [+2.68, +3.76] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | matching | sum_rate | -8.65 [-8.95, -8.37] | ±0.52 | 0.000 | 1.000 | worse |
| ppo | matching | reliable | +7.88 [+7.60, +8.16] | ±0.30 | 0.000 | 1.000 | better |
| ppo | matching | owner_changes | +15.67 [+15.02, +16.33] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | upper_ls | sum_rate | -11.58 [-12.11, -11.05] | ±0.52 | 0.000 | 1.000 | worse |
| ppo | upper_ls | reliable | +0.97 [+0.74, +1.17] | ±0.30 | 0.000 | 1.000 | better |
| ppo | upper_ls | owner_changes | -12.42 [-13.25, -11.64] | ±2.00 | 0.000 | 1.000 | better |
| ppo | upper_sumrate | sum_rate | -34.26 [-34.69, -33.84] | ±0.52 | 0.000 | 1.000 | worse |
| ppo | upper_sumrate | reliable | +10.21 [+9.96, +10.45] | ±0.30 | 0.000 | 1.000 | better |
| ppo | upper_sumrate | owner_changes | -93.58 [-93.94, -93.22] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | ddqn5k | sum_rate | +2.57 [+2.37, +2.76] | ±0.56 | 0.000 | 1.000 | better |
| rainbow | ddqn5k | reliable | +0.39 [+0.26, +0.53] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | ddqn5k | owner_changes | -91.73 [-92.24, -91.21] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | ddqn15k | sum_rate | +2.96 [+2.76, +3.15] | ±0.56 | 0.000 | 1.000 | better |
| rainbow | ddqn15k | reliable | +0.05 [-0.07, +0.17] | ±0.30 | 1.000 | 0.007 | equivalent |
| rainbow | ddqn15k | owner_changes | -90.31 [-90.82, -89.81] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | ddqn15k_nowarm | sum_rate | +0.46 [+0.30, +0.62] | ±0.56 | 0.000 | 1.000 | better |
| rainbow | ddqn15k_nowarm | reliable | +0.54 [+0.42, +0.65] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | ddqn15k_nowarm | owner_changes | -8.58 [-9.01, -8.14] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | ppo | sum_rate | +2.06 [+1.90, +2.23] | ±0.56 | 0.000 | 1.000 | better |
| rainbow | ppo | reliable | -0.74 [-0.85, -0.64] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | ppo | owner_changes | -3.95 [-4.49, -3.38] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | il | sum_rate | +7.71 [+7.28, +8.14] | ±0.56 | 0.000 | 1.000 | better |
| rainbow | il | reliable | -1.26 [-1.44, -1.09] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | il | owner_changes | -1.12 [-1.81, -0.43] | ±2.00 | 0.017 | 1.000 | better |
| rainbow | hybrid | sum_rate | +0.87 [+0.59, +1.16] | ±0.56 | 0.000 | 1.000 | better |
| rainbow | hybrid | reliable | +1.22 [+1.05, +1.39] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | hybrid | owner_changes | +13.63 [+13.08, +14.22] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | round_robin | sum_rate | -2.07 [-2.38, -1.76] | ±0.56 | 0.000 | 1.000 | worse |
| rainbow | round_robin | reliable | +8.05 [+7.77, +8.32] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | round_robin | owner_changes | +17.95 [+17.38, +18.57] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | randomNp1 | sum_rate | -0.96 [-1.24, -0.68] | ±0.56 | 0.000 | 1.000 | worse |
| rainbow | randomNp1 | reliable | +11.20 [+10.92, +11.49] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | randomNp1 | owner_changes | -105.95 [-106.52, -105.34] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | maxmin_sinr | sum_rate | +16.85 [+16.34, +17.37] | ±0.56 | 0.000 | 1.000 | better |
| rainbow | maxmin_sinr | reliable | +18.59 [+18.09, +19.04] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | maxmin_sinr | owner_changes | -64.00 [-64.94, -62.94] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | greedy_oracle | sum_rate | -12.78 [-13.25, -12.29] | ±0.56 | 0.000 | 1.000 | worse |
| rainbow | greedy_oracle | reliable | +0.11 [-0.09, +0.29] | ±0.30 | 1.000 | 1.000 | inconclusive |
| rainbow | greedy_oracle | owner_changes | -92.19 [-92.80, -91.55] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | coverage_greedy | sum_rate | +4.88 [+4.54, +5.23] | ±0.56 | 0.000 | 1.000 | better |
| rainbow | coverage_greedy | reliable | -1.50 [-1.68, -1.33] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | coverage_greedy | owner_changes | -75.96 [-76.53, -75.37] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | queue_cov_greedy | sum_rate | +7.50 [+7.14, +7.87] | ±0.56 | 0.000 | 1.000 | better |
| rainbow | queue_cov_greedy | reliable | +1.86 [+1.59, +2.14] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | queue_cov_greedy | owner_changes | -92.76 [-93.24, -92.26] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | rotate_cov_greedy | sum_rate | +9.74 [+9.32, +10.15] | ±0.56 | 0.000 | 1.000 | better |
| rainbow | rotate_cov_greedy | reliable | +0.34 [+0.03, +0.64] | ±0.30 | 0.334 | 1.000 | inconclusive |
| rainbow | rotate_cov_greedy | owner_changes | -71.68 [-72.44, -70.90] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | sticky_cov_greedy | sum_rate | +7.53 [+7.11, +7.95] | ±0.56 | 0.000 | 1.000 | better |
| rainbow | sticky_cov_greedy | reliable | -0.88 [-1.09, -0.67] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | sticky_cov_greedy | owner_changes | -0.72 [-1.46, +0.03] | ±2.00 | 0.579 | 0.115 | inconclusive |
| rainbow | matching | sum_rate | -6.59 [-6.90, -6.29] | ±0.56 | 0.000 | 1.000 | worse |
| rainbow | matching | reliable | +7.14 [+6.86, +7.42] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | matching | owner_changes | +11.72 [+11.13, +12.34] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | upper_ls | sum_rate | -9.52 [-10.00, -9.04] | ±0.56 | 0.000 | 1.000 | worse |
| rainbow | upper_ls | reliable | +0.22 [+0.01, +0.41] | ±0.30 | 0.344 | 1.000 | inconclusive |
| rainbow | upper_ls | owner_changes | -16.37 [-17.20, -15.53] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | upper_sumrate | sum_rate | -32.20 [-32.59, -31.80] | ±0.56 | 0.000 | 1.000 | worse |
| rainbow | upper_sumrate | reliable | +9.47 [+9.20, +9.72] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | upper_sumrate | owner_changes | -97.53 [-98.13, -96.89] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ddqn5k | sum_rate | +2.10 [+1.97, +2.23] | ±0.55 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ddqn5k | reliable | -0.15 [-0.31, +0.02] | ±0.30 | 0.579 | 1.000 | inconclusive |
| ddqn15k_nowarm | ddqn5k | owner_changes | -83.15 [-83.63, -82.66] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ddqn15k | sum_rate | +2.49 [+2.36, +2.63] | ±0.55 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ddqn15k | reliable | -0.49 [-0.63, -0.35] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | ddqn15k | owner_changes | -81.73 [-82.19, -81.26] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ppo | sum_rate | +1.60 [+1.45, +1.74] | ±0.55 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ppo | reliable | -1.28 [-1.39, -1.16] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | ppo | owner_changes | +4.63 [+4.17, +5.11] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | il | sum_rate | +7.25 [+6.94, +7.57] | ±0.55 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | il | reliable | -1.80 [-1.95, -1.65] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | il | owner_changes | +7.45 [+6.81, +8.08] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | hybrid | sum_rate | +0.41 [+0.19, +0.62] | ±0.55 | 0.002 | 1.000 | better |
| ddqn15k_nowarm | hybrid | reliable | +0.69 [+0.55, +0.83] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | hybrid | owner_changes | +22.20 [+21.70, +22.73] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | rainbow | sum_rate | -0.46 [-0.62, -0.30] | ±0.55 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | rainbow | reliable | -0.54 [-0.65, -0.42] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | rainbow | owner_changes | +8.58 [+8.14, +9.01] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | round_robin | sum_rate | -2.53 [-2.82, -2.25] | ±0.55 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | round_robin | reliable | +7.51 [+7.25, +7.77] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | round_robin | owner_changes | +26.53 [+26.01, +27.08] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | randomNp1 | sum_rate | -1.42 [-1.65, -1.20] | ±0.55 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | randomNp1 | reliable | +10.67 [+10.39, +10.94] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | randomNp1 | owner_changes | -97.37 [-97.90, -96.83] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | maxmin_sinr | sum_rate | +16.39 [+15.96, +16.80] | ±0.55 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | maxmin_sinr | reliable | +18.05 [+17.59, +18.48] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | maxmin_sinr | owner_changes | -55.42 [-56.37, -54.37] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | greedy_oracle | sum_rate | -13.24 [-13.79, -12.69] | ±0.55 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | greedy_oracle | reliable | -0.43 [-0.61, -0.25] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | greedy_oracle | owner_changes | -83.61 [-84.16, -83.04] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | coverage_greedy | sum_rate | +4.41 [+4.17, +4.67] | ±0.55 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | coverage_greedy | reliable | -2.04 [-2.19, -1.89] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | coverage_greedy | owner_changes | -67.38 [-68.08, -66.65] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | queue_cov_greedy | sum_rate | +7.04 [+6.78, +7.30] | ±0.55 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | queue_cov_greedy | reliable | +1.33 [+1.06, +1.58] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | queue_cov_greedy | owner_changes | -84.18 [-84.70, -83.65] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | rotate_cov_greedy | sum_rate | +9.28 [+8.98, +9.58] | ±0.55 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | rotate_cov_greedy | reliable | -0.20 [-0.49, +0.09] | ±0.30 | 1.000 | 1.000 | inconclusive |
| ddqn15k_nowarm | rotate_cov_greedy | owner_changes | -63.10 [-63.93, -62.28] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | sticky_cov_greedy | sum_rate | +7.06 [+6.76, +7.38] | ±0.55 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | sticky_cov_greedy | reliable | -1.42 [-1.61, -1.23] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | sticky_cov_greedy | owner_changes | +7.86 [+7.15, +8.56] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | matching | sum_rate | -7.06 [-7.34, -6.76] | ±0.55 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | matching | reliable | +6.60 [+6.33, +6.86] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | matching | owner_changes | +20.30 [+19.61, +21.01] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | upper_ls | sum_rate | -9.98 [-10.53, -9.42] | ±0.55 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | upper_ls | reliable | -0.31 [-0.50, -0.13] | ±0.30 | 0.011 | 1.000 | worse |
| ddqn15k_nowarm | upper_ls | owner_changes | -7.79 [-8.62, -6.96] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | upper_sumrate | sum_rate | -32.67 [-33.08, -32.26] | ±0.55 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | upper_sumrate | reliable | +8.93 [+8.70, +9.15] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | upper_sumrate | owner_changes | -88.95 [-89.51, -88.39] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | ddqn5k | sum_rate | -0.39 [-0.48, -0.31] | ±0.50 | 0.000 | 1.000 | worse |
| ddqn15k | ddqn5k | reliable | +0.34 [+0.26, +0.42] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | ddqn5k | owner_changes | -1.41 [-1.54, -1.28] | ±2.00 | 0.000 | 0.000 | better |
| ddqn15k | ddqn15k_nowarm | sum_rate | -2.49 [-2.63, -2.36] | ±0.50 | 0.000 | 1.000 | worse |
| ddqn15k | ddqn15k_nowarm | reliable | +0.49 [+0.35, +0.63] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | ddqn15k_nowarm | owner_changes | +81.73 [+81.26, +82.19] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | sum_rate | -0.89 [-1.02, -0.77] | ±0.50 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | reliable | -0.79 [-0.90, -0.69] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | owner_changes | +86.36 [+86.03, +86.69] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | il | sum_rate | +4.75 [+4.45, +5.07] | ±0.50 | 0.000 | 1.000 | better |
| ddqn15k | il | reliable | -1.31 [-1.49, -1.13] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | il | owner_changes | +89.19 [+88.77, +89.61] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | hybrid | sum_rate | -2.08 [-2.33, -1.83] | ±0.50 | 0.000 | 1.000 | worse |
| ddqn15k | hybrid | reliable | +1.18 [+0.98, +1.37] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | hybrid | owner_changes | +103.94 [+103.68, +104.21] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | rainbow | sum_rate | -2.96 [-3.15, -2.76] | ±0.50 | 0.000 | 1.000 | worse |
| ddqn15k | rainbow | reliable | -0.05 [-0.17, +0.07] | ±0.30 | 1.000 | 0.007 | equivalent |
| ddqn15k | rainbow | owner_changes | +90.31 [+89.81, +90.82] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | round_robin | sum_rate | -5.02 [-5.29, -4.75] | ±0.50 | 0.000 | 1.000 | worse |
| ddqn15k | round_robin | reliable | +8.00 [+7.74, +8.25] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | round_robin | owner_changes | +108.27 [+107.99, +108.54] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | randomNp1 | sum_rate | -3.92 [-4.13, -3.70] | ±0.50 | 0.000 | 1.000 | worse |
| ddqn15k | randomNp1 | reliable | +11.15 [+10.88, +11.43] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | randomNp1 | owner_changes | -15.64 [-15.92, -15.36] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | maxmin_sinr | sum_rate | +13.89 [+13.47, +14.31] | ±0.50 | 0.000 | 1.000 | better |
| ddqn15k | maxmin_sinr | reliable | +18.54 [+18.04, +19.01] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | maxmin_sinr | owner_changes | +26.31 [+25.49, +27.20] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | sum_rate | -15.73 [-16.31, -15.15] | ±0.50 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | reliable | +0.06 [-0.17, +0.28] | ±0.30 | 1.000 | 1.000 | inconclusive |
| ddqn15k | greedy_oracle | owner_changes | -1.88 [-2.15, -1.59] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | coverage_greedy | sum_rate | +1.92 [+1.69, +2.16] | ±0.50 | 0.000 | 1.000 | better |
| ddqn15k | coverage_greedy | reliable | -1.55 [-1.74, -1.37] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | owner_changes | +14.36 [+13.73, +15.00] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | queue_cov_greedy | sum_rate | +4.55 [+4.27, +4.81] | ±0.50 | 0.000 | 1.000 | better |
| ddqn15k | queue_cov_greedy | reliable | +1.81 [+1.57, +2.06] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | queue_cov_greedy | owner_changes | -2.44 [-2.88, -1.99] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | rotate_cov_greedy | sum_rate | +6.79 [+6.47, +7.09] | ±0.50 | 0.000 | 1.000 | better |
| ddqn15k | rotate_cov_greedy | reliable | +0.29 [-0.00, +0.57] | ±0.30 | 0.500 | 1.000 | inconclusive |
| ddqn15k | rotate_cov_greedy | owner_changes | +18.64 [+17.89, +19.38] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | sum_rate | +4.57 [+4.27, +4.88] | ±0.50 | 0.000 | 1.000 | better |
| ddqn15k | sticky_cov_greedy | reliable | -0.93 [-1.14, -0.72] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | owner_changes | +89.60 [+89.11, +90.08] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | matching | sum_rate | -9.55 [-9.85, -9.25] | ±0.50 | 0.000 | 1.000 | worse |
| ddqn15k | matching | reliable | +7.09 [+6.82, +7.36] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | matching | owner_changes | +102.03 [+101.46, +102.59] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | upper_ls | sum_rate | -12.47 [-13.07, -11.89] | ±0.50 | 0.000 | 1.000 | worse |
| ddqn15k | upper_ls | reliable | +0.17 [-0.07, +0.40] | ±0.30 | 1.000 | 1.000 | inconclusive |
| ddqn15k | upper_ls | owner_changes | +73.94 [+73.22, +74.66] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | upper_sumrate | sum_rate | -35.16 [-35.58, -34.73] | ±0.50 | 0.000 | 1.000 | worse |
| ddqn15k | upper_sumrate | reliable | +9.42 [+9.15, +9.67] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | upper_sumrate | owner_changes | -7.22 [-7.50, -6.93] | ±2.00 | 0.000 | 1.000 | better |

## s2_val_kappa  (s2, 64 test drops, overrides: evaluation.test_seed=777 evaluation.test_drops=64)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| greedy_oracle | 1 | 40.56 ± 2.04 | 40.56 ± 2.04 | 811.19 ± 40.72 | 0.55 ± 0.00 | 0.00 ± 0.00 | 22.50 ± 0.48 | 4.20 ± 0.41 | 110.01 ± 0.51 | 1283.81 ± 0.26 |
| greedy_sw0p25 | 1 | 39.25 ± 2.07 | 39.25 ± 2.07 | 784.93 ± 41.46 | 0.55 ± 0.00 | 0.00 ± 0.00 | 22.50 ± 0.45 | 4.30 ± 0.44 | 77.11 ± 1.17 | 1267.35 ± 0.58 |
| greedy_sw0p5 | 1 | 37.42 ± 1.96 | 37.42 ± 1.96 | 748.42 ± 39.22 | 0.56 ± 0.00 | 0.00 ± 0.00 | 22.23 ± 0.56 | 4.56 ± 0.44 | 51.62 ± 1.26 | 1254.61 ± 0.63 |
| greedy_sw1 | 1 | 34.39 ± 1.76 | 34.39 ± 1.76 | 687.81 ± 35.21 | 0.57 ± 0.01 | 0.00 ± 0.00 | 22.33 ± 0.55 | 5.11 ± 0.50 | 24.85 ± 1.07 | 1241.22 ± 0.54 |
| greedy_sw2 | 1 | 31.85 ± 1.68 | 31.85 ± 1.68 | 637.10 ± 33.69 | 0.59 ± 0.01 | 0.00 ± 0.00 | 20.11 ± 0.66 | 5.27 ± 0.49 | 8.82 ± 0.60 | 1233.21 ± 0.30 |
| greedy_sw4 | 1 | 31.37 ± 1.77 | 31.37 ± 1.77 | 627.43 ± 35.46 | 0.58 ± 0.01 | 0.01 ± 0.00 | 18.11 ± 0.62 | 5.44 ± 0.48 | 2.24 ± 0.27 | 1229.92 ± 0.14 |
| greedy_sw8 | 1 | 31.77 ± 1.74 | 31.77 ± 1.74 | 635.39 ± 34.75 | 0.56 ± 0.01 | 0.01 ± 0.00 | 16.61 ± 0.60 | 5.89 ± 0.48 | 0.32 ± 0.05 | 1228.96 ± 0.03 |
| sticky_cov_greedy | 1 | 20.50 ± 0.69 | 20.50 ± 0.69 | 409.94 ± 13.72 | 0.76 ± 0.02 | 0.02 ± 0.02 | 23.69 ± 0.70 | 3.52 ± 0.41 | 19.18 ± 1.00 | 1238.39 ± 0.50 |
| coverage_greedy | 1 | 23.13 ± 0.90 | 23.13 ± 0.90 | 462.56 ± 17.95 | 0.67 ± 0.01 | 0.02 ± 0.02 | 24.36 ± 0.55 | 2.53 ± 0.38 | 93.83 ± 1.42 | 1275.72 ± 0.71 |
| matching | 1 | 34.79 ± 1.37 | 34.77 ± 1.38 | 695.46 ± 27.58 | 0.44 ± 0.02 | 0.00 ± 0.00 | 15.39 ± 0.66 | 8.50 ± 0.59 | 6.19 ± 1.08 | 1231.90 ± 0.54 |
| round_robin | 1 | 30.23 ± 1.29 | 30.21 ± 1.30 | 604.28 ± 25.97 | 0.44 ± 0.02 | 0.02 ± 0.01 | 14.69 ± 0.68 | 10.72 ± 0.59 | 0.00 ± 0.00 | 1228.80 ± 0.00 |

## s2_warmstart  (s2, 256 test drops, overrides: -)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| diag_mlp | 1 | 23.09 ± 0.44 | 22.62 ± 0.42 | 452.50 ± 8.42 | 0.23 ± 0.00 | 0.00 ± 0.00 | 2.62 ± 0.17 | 2.38 ± 0.19 | 122.71 ± 0.21 | 1290.16 ± 0.10 |
| diag_nowarm | 3 | 27.63 ± 3.28 | 27.63 ± 3.28 | 552.61 ± 65.52 | 0.62 ± 0.05 | 0.00 ± 0.00 | 21.87 ± 0.57 | 4.07 ± 0.81 | 29.76 ± 2.48 | 1243.68 ± 1.24 |
| diag_nstep128 | 1 | 25.32 ± 0.54 | 25.32 ± 0.54 | 506.43 ± 10.70 | 0.62 ± 0.01 | 0.01 ± 0.01 | 22.20 ± 0.36 | 2.98 ± 0.20 | 109.98 ± 0.38 | 1283.79 ± 0.19 |
| diag_nstep32 | 1 | 25.44 ± 0.53 | 25.44 ± 0.53 | 508.89 ± 10.68 | 0.63 ± 0.01 | 0.01 ± 0.00 | 22.37 ± 0.35 | 2.83 ± 0.20 | 110.91 ± 0.38 | 1284.25 ± 0.19 |
| diag_resetheads | 3 | 25.64 ± 0.14 | 25.64 ± 0.14 | 512.72 ± 2.82 | 0.63 ± 0.01 | 0.01 ± 0.00 | 21.77 ± 0.74 | 2.70 ± 0.24 | 109.85 ± 9.52 | 1283.72 ± 4.76 |
| diag_shrinkperturb | 3 | 27.87 ± 2.05 | 27.87 ± 2.05 | 557.47 ± 40.94 | 0.62 ± 0.01 | 0.00 ± 0.00 | 22.74 ± 0.38 | 3.53 ± 0.73 | 39.96 ± 19.36 | 1248.78 ± 9.68 |
| ddqn5k | 5 | 25.39 ± 0.54 | 25.39 ± 0.54 | 507.75 ± 10.85 | 0.63 ± 0.01 | 0.01 ± 0.00 | 22.13 ± 0.21 | 2.67 ± 0.07 | 109.68 ± 1.70 | 1283.64 ± 0.85 |
| sticky_cov_greedy | 1 | 20.43 ± 0.36 | 20.43 ± 0.36 | 408.58 ± 7.18 | 0.73 ± 0.01 | 0.02 ± 0.01 | 23.41 ± 0.34 | 3.80 ± 0.22 | 18.67 ± 0.46 | 1238.14 ± 0.23 |

## s3_extra  (s3, 256 test drops, overrides: -)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| rainbow | 10 | 178.36 ± 2.22 | 139.38 ± 1.21 | 92.92 ± 0.81 | 0.65 ± 0.00 | 0.21 ± 0.03 | 27.26 ± 0.34 | 0.77 ± 0.31 | 64.74 ± 23.62 | 1261.17 ± 11.81 |
| ppo_scratch | 10 | 180.69 ± 3.66 | 142.00 ± 2.02 | 94.67 ± 1.35 | 0.66 ± 0.02 | 0.17 ± 0.06 | 25.95 ± 0.70 | 1.41 ± 0.34 | 0.88 ± 0.46 | 1229.24 ± 0.23 |
| ppo | 10 | 182.36 ± 0.98 | 140.97 ± 2.17 | 93.98 ± 1.45 | 0.65 ± 0.01 | 0.23 ± 0.04 | 27.83 ± 0.36 | 0.62 ± 0.12 | 35.49 ± 13.48 | 1246.55 ± 6.74 |
| ddqn15k_nowarm | 5 | 180.42 ± 3.91 | 139.79 ± 2.20 | 93.19 ± 1.46 | 0.65 ± 0.02 | 0.17 ± 0.08 | 26.47 ± 0.78 | 0.91 ± 0.33 | 47.32 ± 47.17 | 1252.46 ± 23.58 |
| greedy_oracle | 1 | 231.36 ± 2.84 | 168.20 ± 1.54 | 112.13 ± 1.02 | 0.74 ± 0.01 | 0.71 ± 0.07 | 28.85 ± 0.12 | 0.32 ± 0.06 | 123.16 ± 0.06 | 1290.38 ± 0.03 |
| coverage_greedy | 1 | 203.18 ± 4.06 | 156.28 ± 2.35 | 104.18 ± 1.57 | 0.72 ± 0.01 | 0.94 ± 0.06 | 29.95 ± 0.03 | 0.01 ± 0.01 | 82.03 ± 1.64 | 1269.82 ± 0.82 |
| sticky_cov_greedy | 1 | 163.08 ± 3.31 | 134.55 ± 2.18 | 89.70 ± 1.45 | 0.66 ± 0.01 | 0.66 ± 0.03 | 29.73 ± 0.07 | 0.01 ± 0.01 | 4.91 ± 0.24 | 1231.26 ± 0.12 |
| matching | 1 | 186.26 ± 2.67 | 143.88 ± 1.61 | 95.92 ± 1.08 | 0.66 ± 0.01 | 0.09 ± 0.01 | 25.12 ± 0.17 | 1.60 ± 0.15 | 2.75 ± 0.28 | 1230.17 ± 0.14 |

ST: reference minus policy on the same drops, 95% CI; Holm-corrected over the 84 tests of this file (difference and TOST families); margins: sum rate ±2 % of the reference, reliable ±0.3, owner changes ±2. Verdict = reference is better / worse / equivalent / inconclusive.

| reference | policy | metric | diff [95% CI] | margin | p diff (Holm) | p TOST (Holm) | verdict |
|---|---|---|---|---|---|---|---|
| ppo | rainbow | sum_rate | +4.00 [+3.82, +4.18] | ±3.65 | 0.000 | 1.000 | better |
| ppo | rainbow | reliable | +0.57 [+0.49, +0.65] | ±0.30 | 0.000 | 1.000 | better |
| ppo | rainbow | owner_changes | -29.25 [-29.67, -28.82] | ±2.00 | 0.000 | 1.000 | better |
| ppo | ppo_scratch | sum_rate | +1.66 [+1.38, +1.95] | ±3.65 | 0.000 | 0.000 | better |
| ppo | ppo_scratch | reliable | +1.88 [+1.76, +2.01] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ppo_scratch | owner_changes | +34.61 [+34.38, +34.84] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | ddqn15k_nowarm | sum_rate | +1.94 [+1.71, +2.16] | ±3.65 | 0.000 | 0.000 | better |
| ppo | ddqn15k_nowarm | reliable | +1.35 [+1.25, +1.46] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ddqn15k_nowarm | owner_changes | -11.83 [-12.23, -11.42] | ±2.00 | 0.000 | 1.000 | better |
| ppo | greedy_oracle | sum_rate | -49.00 [-49.35, -48.65] | ±3.65 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | reliable | -1.03 [-1.12, -0.93] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | owner_changes | -87.67 [-87.89, -87.43] | ±2.00 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | sum_rate | -20.82 [-22.95, -18.67] | ±3.65 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | reliable | -2.12 [-2.26, -1.98] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | owner_changes | -46.54 [-48.12, -44.99] | ±2.00 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | sum_rate | +19.28 [+17.85, +20.75] | ±3.65 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | reliable | -1.90 [-2.04, -1.76] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | owner_changes | +30.58 [+30.19, +30.97] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | matching | sum_rate | -3.90 [-4.18, -3.63] | ±3.65 | 0.000 | 1.000 | worse |
| ppo | matching | reliable | +2.71 [+2.56, +2.87] | ±0.30 | 0.000 | 1.000 | better |
| ppo | matching | owner_changes | +32.74 [+32.40, +33.08] | ±2.00 | 0.000 | 1.000 | worse |
| ppo_scratch | rainbow | sum_rate | +2.34 [+2.12, +2.55] | ±3.61 | 0.000 | 0.000 | better |
| ppo_scratch | rainbow | reliable | -1.31 [-1.40, -1.22] | ±0.30 | 0.000 | 1.000 | worse |
| ppo_scratch | rainbow | owner_changes | -63.86 [-64.16, -63.57] | ±2.00 | 0.000 | 1.000 | better |
| ppo_scratch | ppo | sum_rate | -1.66 [-1.95, -1.38] | ±3.61 | 0.000 | 0.000 | worse |
| ppo_scratch | ppo | reliable | -1.88 [-2.01, -1.76] | ±0.30 | 0.000 | 1.000 | worse |
| ppo_scratch | ppo | owner_changes | -34.61 [-34.84, -34.38] | ±2.00 | 0.000 | 1.000 | better |
| ppo_scratch | ddqn15k_nowarm | sum_rate | +0.27 [+0.04, +0.51] | ±3.61 | 0.046 | 0.000 | better |
| ppo_scratch | ddqn15k_nowarm | reliable | -0.53 [-0.60, -0.46] | ±0.30 | 0.000 | 1.000 | worse |
| ppo_scratch | ddqn15k_nowarm | owner_changes | -46.44 [-46.71, -46.16] | ±2.00 | 0.000 | 1.000 | better |
| ppo_scratch | greedy_oracle | sum_rate | -50.66 [-51.16, -50.16] | ±3.61 | 0.000 | 1.000 | worse |
| ppo_scratch | greedy_oracle | reliable | -2.91 [-3.07, -2.75] | ±0.30 | 0.000 | 1.000 | worse |
| ppo_scratch | greedy_oracle | owner_changes | -122.28 [-122.35, -122.20] | ±2.00 | 0.000 | 1.000 | better |
| ppo_scratch | coverage_greedy | sum_rate | -22.48 [-24.69, -20.25] | ±3.61 | 0.000 | 1.000 | worse |
| ppo_scratch | coverage_greedy | reliable | -4.00 [-4.19, -3.82] | ±0.30 | 0.000 | 1.000 | worse |
| ppo_scratch | coverage_greedy | owner_changes | -81.15 [-82.81, -79.53] | ±2.00 | 0.000 | 1.000 | better |
| ppo_scratch | sticky_cov_greedy | sum_rate | +17.62 [+16.14, +19.12] | ±3.61 | 0.000 | 1.000 | better |
| ppo_scratch | sticky_cov_greedy | reliable | -3.78 [-3.96, -3.60] | ±0.30 | 0.000 | 1.000 | worse |
| ppo_scratch | sticky_cov_greedy | owner_changes | -4.03 [-4.26, -3.80] | ±2.00 | 0.000 | 1.000 | better |
| ppo_scratch | matching | sum_rate | -5.57 [-5.77, -5.36] | ±3.61 | 0.000 | 1.000 | worse |
| ppo_scratch | matching | reliable | +0.83 [+0.72, +0.94] | ±0.30 | 0.000 | 1.000 | better |
| ppo_scratch | matching | owner_changes | -1.87 [-2.15, -1.59] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | ppo_scratch | sum_rate | -2.34 [-2.55, -2.12] | ±3.57 | 0.000 | 0.000 | worse |
| rainbow | ppo_scratch | reliable | +1.31 [+1.22, +1.40] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | ppo_scratch | owner_changes | +63.86 [+63.57, +64.16] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | ppo | sum_rate | -4.00 [-4.18, -3.82] | ±3.57 | 0.000 | 1.000 | worse |
| rainbow | ppo | reliable | -0.57 [-0.65, -0.49] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | ppo | owner_changes | +29.25 [+28.82, +29.67] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | ddqn15k_nowarm | sum_rate | -2.06 [-2.22, -1.91] | ±3.57 | 0.000 | 0.000 | worse |
| rainbow | ddqn15k_nowarm | reliable | +0.79 [+0.72, +0.85] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | ddqn15k_nowarm | owner_changes | +17.42 [+17.18, +17.67] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | greedy_oracle | sum_rate | -53.00 [-53.39, -52.61] | ±3.57 | 0.000 | 1.000 | worse |
| rainbow | greedy_oracle | reliable | -1.59 [-1.73, -1.46] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | greedy_oracle | owner_changes | -58.41 [-58.73, -58.10] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | coverage_greedy | sum_rate | -24.82 [-26.96, -22.70] | ±3.57 | 0.000 | 1.000 | worse |
| rainbow | coverage_greedy | reliable | -2.69 [-2.86, -2.53] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | coverage_greedy | owner_changes | -17.29 [-19.10, -15.53] | ±2.00 | 0.000 | 1.000 | better |
| rainbow | sticky_cov_greedy | sum_rate | +15.28 [+13.85, +16.71] | ±3.57 | 0.000 | 1.000 | better |
| rainbow | sticky_cov_greedy | reliable | -2.47 [-2.62, -2.32] | ±0.30 | 0.000 | 1.000 | worse |
| rainbow | sticky_cov_greedy | owner_changes | +59.83 [+59.58, +60.08] | ±2.00 | 0.000 | 1.000 | worse |
| rainbow | matching | sum_rate | -7.90 [-8.13, -7.68] | ±3.57 | 0.000 | 1.000 | worse |
| rainbow | matching | reliable | +2.14 [+2.02, +2.27] | ±0.30 | 0.000 | 1.000 | better |
| rainbow | matching | owner_changes | +61.99 [+61.64, +62.34] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | rainbow | sum_rate | +2.06 [+1.91, +2.22] | ±3.61 | 0.000 | 0.000 | better |
| ddqn15k_nowarm | rainbow | reliable | -0.79 [-0.85, -0.72] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | rainbow | owner_changes | -17.42 [-17.67, -17.18] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ppo_scratch | sum_rate | -0.27 [-0.51, -0.04] | ±3.61 | 0.046 | 0.000 | worse |
| ddqn15k_nowarm | ppo_scratch | reliable | +0.53 [+0.46, +0.60] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ppo_scratch | owner_changes | +46.44 [+46.16, +46.71] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | ppo | sum_rate | -1.94 [-2.16, -1.71] | ±3.61 | 0.000 | 0.000 | worse |
| ddqn15k_nowarm | ppo | reliable | -1.35 [-1.46, -1.25] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | ppo | owner_changes | +11.83 [+11.42, +12.23] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | greedy_oracle | sum_rate | -50.94 [-51.32, -50.55] | ±3.61 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | greedy_oracle | reliable | -2.38 [-2.53, -2.23] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | greedy_oracle | owner_changes | -75.84 [-76.13, -75.54] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | coverage_greedy | sum_rate | -22.75 [-24.88, -20.61] | ±3.61 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | coverage_greedy | reliable | -3.48 [-3.66, -3.30] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | coverage_greedy | owner_changes | -34.71 [-36.58, -32.93] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | sticky_cov_greedy | sum_rate | +17.35 [+15.92, +18.77] | ±3.61 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | sticky_cov_greedy | reliable | -3.26 [-3.43, -3.08] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | sticky_cov_greedy | owner_changes | +42.41 [+42.18, +42.65] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | matching | sum_rate | -5.84 [-6.07, -5.61] | ±3.61 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | matching | reliable | +1.35 [+1.23, +1.48] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | matching | owner_changes | +44.57 [+44.22, +44.93] | ±2.00 | 0.000 | 1.000 | worse |

## s3_matching_wx0  (s3, 256 test drops, overrides: reconfiguration.w_reconf=0.0)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| matching | 1 | 191.37 ± 2.63 | 146.87 ± 1.57 | 97.91 ± 1.04 | 0.67 ± 0.01 | 0.12 ± 0.01 | 25.26 ± 0.22 | 0.93 ± 0.11 | 119.09 ± 0.18 | 1288.34 ± 0.09 |

## s3_matching_wx0p25  (s3, 256 test drops, overrides: reconfiguration.w_reconf=0.25)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| matching | 1 | 186.37 ± 2.65 | 143.42 ± 1.61 | 95.61 ± 1.07 | 0.66 ± 0.01 | 0.10 ± 0.01 | 25.35 ± 0.19 | 1.23 ± 0.12 | 13.01 ± 0.57 | 1235.31 ± 0.28 |

## s3_matching_wx1  (s3, 256 test drops, overrides: reconfiguration.w_reconf=1.0)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| matching | 1 | 186.59 ± 2.64 | 144.38 ± 1.58 | 96.26 ± 1.05 | 0.66 ± 0.01 | 0.08 ± 0.01 | 25.11 ± 0.14 | 1.82 ± 0.16 | 0.22 ± 0.06 | 1228.91 ± 0.03 |

## s3_matching_wx2  (s3, 256 test drops, overrides: reconfiguration.w_reconf=2.0)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| matching | 1 | 186.64 ± 2.63 | 144.44 ± 1.58 | 96.29 ± 1.05 | 0.66 ± 0.01 | 0.08 ± 0.01 | 25.11 ± 0.14 | 1.86 ± 0.16 | 0.00 ± 0.00 | 1228.80 ± 0.00 |

## s3_position_only  (s3, 256 test drops, overrides: alignment.csi=position)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ddqn15k | 10 | 148.14 ± 4.67 | 117.60 ± 2.08 | 78.40 ± 1.39 | 0.56 ± 0.01 | 0.04 ± 0.00 | 22.26 ± 0.26 | 2.29 ± 0.09 | 113.74 ± 4.05 | 1285.67 ± 2.03 |
| ddqn15k_nowarm | 5 | 154.87 ± 8.49 | 118.60 ± 2.03 | 79.07 ± 1.35 | 0.55 ± 0.01 | 0.05 ± 0.00 | 22.73 ± 0.18 | 2.12 ± 0.12 | 42.81 ± 51.58 | 1250.21 ± 25.79 |
| ppo | 10 | 150.96 ± 4.40 | 117.53 ± 2.11 | 78.36 ± 1.40 | 0.55 ± 0.01 | 0.04 ± 0.00 | 22.37 ± 0.25 | 2.23 ± 0.07 | 32.25 ± 11.81 | 1244.93 ± 5.90 |
| il | 10 | 156.37 ± 0.73 | 121.39 ± 0.33 | 80.93 ± 0.22 | 0.57 ± 0.00 | 0.05 ± 0.00 | 22.85 ± 0.05 | 2.08 ± 0.03 | 116.78 ± 0.88 | 1287.19 ± 0.44 |
| hybrid | 5 | 176.97 ± 0.25 | 125.04 ± 0.08 | 83.36 ± 0.05 | 0.56 ± 0.00 | 0.05 ± 0.00 | 22.86 ± 0.05 | 2.07 ± 0.03 | 114.80 ± 2.65 | 1286.20 ± 1.33 |
| coverage_greedy | 1 | 177.20 ± 3.34 | 125.37 ± 1.98 | 83.58 ± 1.32 | 0.56 ± 0.01 | 0.05 ± 0.01 | 22.85 ± 0.30 | 2.08 ± 0.17 | 93.12 ± 0.21 | 1275.36 ± 0.11 |
| sticky_cov_greedy | 1 | 162.60 ± 2.98 | 122.51 ± 1.90 | 81.67 ± 1.27 | 0.56 ± 0.01 | 0.05 ± 0.01 | 22.88 ± 0.30 | 2.13 ± 0.17 | 0.04 ± 0.01 | 1228.82 ± 0.00 |
| greedy_oracle | 1 | 177.36 ± 3.33 | 125.07 ± 1.97 | 83.38 ± 1.31 | 0.56 ± 0.01 | 0.05 ± 0.01 | 22.89 ± 0.30 | 2.10 ± 0.18 | 119.77 ± 0.21 | 1288.68 ± 0.10 |
| matching | 1 | 158.86 ± 2.98 | 119.11 ± 1.88 | 79.41 ± 1.25 | 0.55 ± 0.01 | 0.05 ± 0.01 | 22.77 ± 0.31 | 2.03 ± 0.18 | 0.54 ± 0.03 | 1229.07 ± 0.02 |

ST: reference minus policy on the same drops, 95% CI; Holm-corrected over the 96 tests of this file (difference and TOST families); margins: sum rate ±2 % of the reference, reliable ±0.3, owner changes ±2. Verdict = reference is better / worse / equivalent / inconclusive.

| reference | policy | metric | diff [95% CI] | margin | p diff (Holm) | p TOST (Holm) | verdict |
|---|---|---|---|---|---|---|---|
| hybrid | ddqn15k | sum_rate | +28.83 [+28.07, +29.59] | ±3.54 | 0.000 | 1.000 | better |
| hybrid | ddqn15k | reliable | +0.60 [+0.53, +0.68] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | ddqn15k | owner_changes | +1.06 [+0.57, +1.54] | ±2.00 | 0.000 | 0.007 | worse |
| hybrid | ddqn15k_nowarm | sum_rate | +22.10 [+21.42, +22.78] | ±3.54 | 0.000 | 1.000 | better |
| hybrid | ddqn15k_nowarm | reliable | +0.13 [+0.07, +0.20] | ±0.30 | 0.001 | 0.000 | better |
| hybrid | ddqn15k_nowarm | owner_changes | +71.99 [+71.68, +72.30] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | ppo | sum_rate | +26.01 [+25.26, +26.78] | ±3.54 | 0.000 | 1.000 | better |
| hybrid | ppo | reliable | +0.49 [+0.43, +0.56] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | ppo | owner_changes | +82.55 [+82.22, +82.88] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | il | sum_rate | +20.60 [+20.05, +21.18] | ±3.54 | 0.000 | 1.000 | better |
| hybrid | il | reliable | +0.01 [-0.04, +0.07] | ±0.30 | 1.000 | 0.000 | equivalent |
| hybrid | il | owner_changes | -1.98 [-2.21, -1.76] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | coverage_greedy | sum_rate | -0.23 [-0.43, -0.05] | ±3.54 | 0.123 | 0.000 | equivalent |
| hybrid | coverage_greedy | reliable | +0.01 [-0.08, +0.11] | ±0.30 | 1.000 | 0.000 | equivalent |
| hybrid | coverage_greedy | owner_changes | +21.68 [+21.42, +21.96] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | sticky_cov_greedy | sum_rate | +14.37 [+13.77, +15.04] | ±3.54 | 0.000 | 1.000 | better |
| hybrid | sticky_cov_greedy | reliable | -0.02 [-0.13, +0.09] | ±0.30 | 1.000 | 0.000 | equivalent |
| hybrid | sticky_cov_greedy | owner_changes | +114.76 [+114.56, +114.97] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | greedy_oracle | sum_rate | -0.39 [-0.55, -0.24] | ±3.54 | 0.000 | 0.000 | worse |
| hybrid | greedy_oracle | reliable | -0.03 [-0.14, +0.07] | ±0.30 | 1.000 | 0.000 | equivalent |
| hybrid | greedy_oracle | owner_changes | -4.97 [-5.15, -4.79] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | matching | sum_rate | +18.11 [+17.51, +18.73] | ±3.54 | 0.000 | 1.000 | better |
| hybrid | matching | reliable | +0.09 [-0.02, +0.20] | ±0.30 | 0.584 | 0.009 | equivalent |
| hybrid | matching | owner_changes | +114.26 [+114.05, +114.47] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | ddqn15k | sum_rate | +2.82 [+2.55, +3.07] | ±3.02 | 0.000 | 1.000 | better |
| ppo | ddqn15k | reliable | +0.11 [+0.07, +0.16] | ±0.30 | 0.000 | 0.000 | better |
| ppo | ddqn15k | owner_changes | -81.49 [-82.00, -80.98] | ±2.00 | 0.000 | 1.000 | better |
| ppo | ddqn15k_nowarm | sum_rate | -3.91 [-4.29, -3.55] | ±3.02 | 0.000 | 1.000 | worse |
| ppo | ddqn15k_nowarm | reliable | -0.36 [-0.42, -0.30] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | ddqn15k_nowarm | owner_changes | -10.56 [-10.78, -10.34] | ±2.00 | 0.000 | 1.000 | better |
| ppo | il | sum_rate | -5.41 [-5.84, -4.98] | ±3.02 | 0.000 | 1.000 | worse |
| ppo | il | reliable | -0.48 [-0.53, -0.43] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | il | owner_changes | -84.53 [-84.75, -84.31] | ±2.00 | 0.000 | 1.000 | better |
| ppo | hybrid | sum_rate | -26.01 [-26.78, -25.26] | ±3.02 | 0.000 | 1.000 | worse |
| ppo | hybrid | reliable | -0.49 [-0.56, -0.43] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | hybrid | owner_changes | -82.55 [-82.88, -82.22] | ±2.00 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | sum_rate | -26.25 [-27.01, -25.50] | ±3.02 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | reliable | -0.48 [-0.58, -0.37] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | owner_changes | -60.87 [-61.13, -60.59] | ±2.00 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | sum_rate | -11.64 [-12.28, -11.01] | ±3.02 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | reliable | -0.51 [-0.61, -0.40] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | owner_changes | +32.22 [+32.01, +32.42] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | sum_rate | -26.40 [-27.23, -25.60] | ±3.02 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | reliable | -0.52 [-0.63, -0.42] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | owner_changes | -87.52 [-87.84, -87.20] | ±2.00 | 0.000 | 1.000 | better |
| ppo | matching | sum_rate | -7.90 [-8.29, -7.51] | ±3.02 | 0.000 | 1.000 | worse |
| ppo | matching | reliable | -0.40 [-0.51, -0.29] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | matching | owner_changes | +31.71 [+31.52, +31.91] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | ddqn15k | sum_rate | +6.73 [+6.34, +7.12] | ±3.10 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ddqn15k | reliable | +0.47 [+0.40, +0.54] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ddqn15k | owner_changes | -70.93 [-71.39, -70.46] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ppo | sum_rate | +3.91 [+3.55, +4.29] | ±3.10 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ppo | reliable | +0.36 [+0.30, +0.42] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ppo | owner_changes | +10.56 [+10.34, +10.78] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | il | sum_rate | -1.50 [-1.78, -1.22] | ±3.10 | 0.000 | 0.000 | worse |
| ddqn15k_nowarm | il | reliable | -0.12 [-0.18, -0.06] | ±0.30 | 0.001 | 0.000 | worse |
| ddqn15k_nowarm | il | owner_changes | -73.97 [-74.17, -73.77] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | hybrid | sum_rate | -22.10 [-22.78, -21.42] | ±3.10 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | hybrid | reliable | -0.13 [-0.20, -0.07] | ±0.30 | 0.001 | 0.000 | worse |
| ddqn15k_nowarm | hybrid | owner_changes | -71.99 [-72.30, -71.68] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | coverage_greedy | sum_rate | -22.33 [-23.01, -21.67] | ±3.10 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | coverage_greedy | reliable | -0.12 [-0.22, -0.01] | ±0.30 | 0.189 | 0.022 | equivalent |
| ddqn15k_nowarm | coverage_greedy | owner_changes | -50.31 [-50.59, -50.03] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | sticky_cov_greedy | sum_rate | -7.72 [-8.27, -7.19] | ±3.10 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | sticky_cov_greedy | reliable | -0.15 [-0.26, -0.04] | ±0.30 | 0.069 | 0.258 | inconclusive |
| ddqn15k_nowarm | sticky_cov_greedy | owner_changes | +42.78 [+42.58, +42.96] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | greedy_oracle | sum_rate | -22.49 [-23.23, -21.79] | ±3.10 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | greedy_oracle | reliable | -0.16 [-0.27, -0.06] | ±0.30 | 0.022 | 0.442 | worse |
| ddqn15k_nowarm | greedy_oracle | owner_changes | -76.96 [-77.26, -76.68] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | matching | sum_rate | -3.99 [-4.38, -3.60] | ±3.10 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | matching | reliable | -0.04 [-0.16, +0.08] | ±0.30 | 1.000 | 0.001 | equivalent |
| ddqn15k_nowarm | matching | owner_changes | +42.27 [+42.09, +42.45] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | ddqn15k_nowarm | sum_rate | -6.73 [-7.12, -6.34] | ±2.96 | 0.000 | 1.000 | worse |
| ddqn15k | ddqn15k_nowarm | reliable | -0.47 [-0.54, -0.40] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | ddqn15k_nowarm | owner_changes | +70.93 [+70.46, +71.39] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | sum_rate | -2.82 [-3.07, -2.55] | ±2.96 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | reliable | -0.11 [-0.16, -0.07] | ±0.30 | 0.000 | 0.000 | worse |
| ddqn15k | ppo | owner_changes | +81.49 [+80.98, +82.00] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | il | sum_rate | -8.23 [-8.66, -7.78] | ±2.96 | 0.000 | 1.000 | worse |
| ddqn15k | il | reliable | -0.59 [-0.66, -0.53] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | il | owner_changes | -3.04 [-3.47, -2.62] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | hybrid | sum_rate | -28.83 [-29.59, -28.07] | ±2.96 | 0.000 | 1.000 | worse |
| ddqn15k | hybrid | reliable | -0.60 [-0.68, -0.53] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | hybrid | owner_changes | -1.06 [-1.54, -0.57] | ±2.00 | 0.000 | 0.007 | better |
| ddqn15k | coverage_greedy | sum_rate | -29.06 [-29.84, -28.30] | ±2.96 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | reliable | -0.59 [-0.70, -0.48] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | owner_changes | +20.62 [+20.06, +21.20] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | sum_rate | -14.45 [-15.07, -13.84] | ±2.96 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | reliable | -0.62 [-0.73, -0.51] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | owner_changes | +113.71 [+113.28, +114.13] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | sum_rate | -29.22 [-30.05, -28.42] | ±2.96 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | reliable | -0.64 [-0.75, -0.52] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | owner_changes | -6.03 [-6.48, -5.58] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | matching | sum_rate | -10.72 [-11.20, -10.24] | ±2.96 | 0.000 | 1.000 | worse |
| ddqn15k | matching | reliable | -0.51 [-0.63, -0.40] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | matching | owner_changes | +113.20 [+112.77, +113.64] | ±2.00 | 0.000 | 1.000 | worse |

## s3_position_retrained  (s3, 256 test drops, overrides: alignment.csi=position)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ppo_pos | 3 | 169.02 ± 2.33 | 122.01 ± 3.71 | 81.34 ± 2.47 | 0.55 ± 0.03 | 0.05 ± 0.00 | 22.82 ± 0.18 | 2.06 ± 0.05 | 5.90 ± 3.68 | 1231.75 ± 1.84 |

## s3_retsel  (s3, 256 test drops, overrides: -)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ppo_rs | 5 | 184.11 ± 2.87 | 139.29 ± 2.03 | 92.86 ± 1.35 | 0.64 ± 0.01 | 0.13 ± 0.07 | 25.58 ± 1.28 | 1.21 ± 0.25 | 4.83 ± 3.64 | 1231.22 ± 1.82 |
| ppo_scratch_rs | 5 | 187.21 ± 0.67 | 138.38 ± 3.53 | 92.25 ± 2.35 | 0.62 ± 0.02 | 0.07 ± 0.00 | 23.65 ± 0.21 | 1.93 ± 0.03 | 0.66 ± 0.58 | 1229.13 ± 0.29 |
| hybrid_rs | 5 | 224.69 ± 8.24 | 164.65 ± 4.66 | 109.76 ± 3.10 | 0.73 ± 0.02 | 0.65 ± 0.07 | 28.83 ± 0.24 | 0.35 ± 0.05 | 104.46 ± 18.44 | 1281.03 ± 9.22 |
| il_rs | 5 | 188.18 ± 0.18 | 145.54 ± 0.29 | 97.03 ± 0.19 | 0.67 ± 0.00 | 0.20 ± 0.01 | 27.35 ± 0.14 | 0.86 ± 0.05 | 121.08 ± 0.41 | 1289.34 ± 0.21 |
| coverage_greedy | 1 | 203.18 ± 4.06 | 156.28 ± 2.35 | 104.18 ± 1.57 | 0.72 ± 0.01 | 0.94 ± 0.06 | 29.95 ± 0.03 | 0.01 ± 0.01 | 82.03 ± 1.64 | 1269.82 ± 0.82 |
| sticky_cov_greedy | 1 | 163.08 ± 3.31 | 134.55 ± 2.18 | 89.70 ± 1.45 | 0.66 ± 0.01 | 0.66 ± 0.03 | 29.73 ± 0.07 | 0.01 ± 0.01 | 4.91 ± 0.24 | 1231.26 ± 0.12 |
| greedy_oracle | 1 | 231.36 ± 2.84 | 168.20 ± 1.54 | 112.13 ± 1.02 | 0.74 ± 0.01 | 0.71 ± 0.07 | 28.85 ± 0.12 | 0.32 ± 0.06 | 123.16 ± 0.06 | 1290.38 ± 0.03 |
| matching | 1 | 186.26 ± 2.67 | 143.88 ± 1.61 | 95.92 ± 1.08 | 0.66 ± 0.01 | 0.09 ± 0.01 | 25.12 ± 0.17 | 1.60 ± 0.15 | 2.75 ± 0.28 | 1230.17 ± 0.14 |

## s3_scoresel  (s3, 256 test drops, overrides: -)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ppo_rs | 5 | 180.77 ± 3.25 | 143.24 ± 1.05 | 95.50 ± 0.70 | 0.67 ± 0.01 | 0.25 ± 0.08 | 27.60 ± 0.60 | 0.66 ± 0.24 | 21.91 ± 16.23 | 1239.76 ± 8.12 |
| ppo_scratch_rs | 5 | 179.43 ± 4.56 | 143.60 ± 3.29 | 95.73 ± 2.19 | 0.68 ± 0.03 | 0.18 ± 0.07 | 26.36 ± 0.63 | 1.27 ± 0.41 | 1.33 ± 0.70 | 1229.47 ± 0.35 |
| hybrid_rs | 5 | 230.93 ± 0.27 | 168.03 ± 0.16 | 112.02 ± 0.11 | 0.74 ± 0.00 | 0.71 ± 0.03 | 28.86 ± 0.07 | 0.33 ± 0.01 | 120.89 ± 1.14 | 1289.25 ± 0.57 |
| il_rs | 5 | 187.29 ± 0.52 | 145.28 ± 1.15 | 96.85 ± 0.77 | 0.67 ± 0.01 | 0.24 ± 0.01 | 27.78 ± 0.11 | 0.79 ± 0.09 | 120.81 ± 0.56 | 1289.21 ± 0.28 |

## s3_switch  (s3, 256 test drops, overrides: -)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| greedy_sw0p25 | 1 | 230.65 ± 2.83 | 167.81 ± 1.54 | 111.87 ± 1.03 | 0.74 ± 0.01 | 0.69 ± 0.06 | 28.82 ± 0.12 | 0.34 ± 0.06 | 114.88 ± 0.11 | 1286.24 ± 0.06 |
| greedy_sw0p5 | 1 | 227.64 ± 2.83 | 166.45 ± 1.57 | 110.97 ± 1.05 | 0.74 ± 0.01 | 0.65 ± 0.06 | 28.77 ± 0.12 | 0.37 ± 0.07 | 101.50 ± 0.18 | 1279.55 ± 0.09 |
| greedy_sw1 | 1 | 217.09 ± 2.81 | 161.67 ± 1.63 | 107.78 ± 1.09 | 0.72 ± 0.01 | 0.52 ± 0.05 | 28.59 ± 0.14 | 0.46 ± 0.08 | 74.42 ± 0.24 | 1266.01 ± 0.12 |
| greedy_sw2 | 1 | 198.89 ± 2.76 | 153.28 ± 1.65 | 102.19 ± 1.10 | 0.70 ± 0.01 | 0.38 ± 0.04 | 28.22 ± 0.16 | 0.59 ± 0.08 | 43.74 ± 0.21 | 1250.67 ± 0.11 |
| greedy_sw4 | 1 | 185.58 ± 2.66 | 146.40 ± 1.65 | 97.60 ± 1.10 | 0.68 ± 0.01 | 0.27 ± 0.03 | 27.47 ± 0.19 | 0.73 ± 0.09 | 21.47 ± 0.14 | 1239.53 ± 0.07 |
| greedy_sw8 | 1 | 181.63 ± 2.65 | 143.43 ± 1.63 | 95.62 ± 1.09 | 0.67 ± 0.01 | 0.19 ± 0.02 | 26.34 ± 0.22 | 0.84 ± 0.11 | 8.07 ± 0.08 | 1232.84 ± 0.04 |

## s3_test  (s3, 256 test drops, overrides: -)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ddqn5k | 5 | 179.11 ± 0.77 | 140.79 ± 1.24 | 93.86 ± 0.83 | 0.66 ± 0.01 | 0.26 ± 0.02 | 27.41 ± 0.11 | 0.34 ± 0.04 | 121.84 ± 0.39 | 1289.72 ± 0.19 |
| ddqn15k | 10 | 179.12 ± 0.41 | 140.39 ± 0.75 | 93.59 ± 0.50 | 0.65 ± 0.00 | 0.30 ± 0.01 | 27.85 ± 0.11 | 0.33 ± 0.06 | 121.59 ± 0.18 | 1289.59 ± 0.09 |
| ddqn15k_nowarm | 5 | 180.42 ± 3.91 | 139.79 ± 2.20 | 93.19 ± 1.46 | 0.65 ± 0.02 | 0.17 ± 0.08 | 26.47 ± 0.78 | 0.91 ± 0.33 | 47.32 ± 47.17 | 1252.46 ± 23.58 |
| ppo | 10 | 182.36 ± 0.98 | 140.97 ± 2.17 | 93.98 ± 1.45 | 0.65 ± 0.01 | 0.23 ± 0.04 | 27.83 ± 0.36 | 0.62 ± 0.12 | 35.49 ± 13.48 | 1246.55 ± 6.74 |
| il | 10 | 187.37 ± 0.19 | 145.42 ± 0.30 | 96.95 ± 0.20 | 0.67 ± 0.00 | 0.24 ± 0.01 | 27.83 ± 0.06 | 0.78 ± 0.04 | 121.31 ± 0.33 | 1289.46 ± 0.16 |
| hybrid | 5 | 230.93 ± 0.27 | 168.03 ± 0.16 | 112.02 ± 0.11 | 0.74 ± 0.00 | 0.71 ± 0.03 | 28.86 ± 0.07 | 0.33 ± 0.01 | 120.89 ± 1.14 | 1289.25 ± 0.57 |
| round_robin | 1 | 178.09 ± 2.66 | 141.92 ± 1.73 | 94.61 ± 1.16 | 0.67 ± 0.01 | 0.27 ± 0.03 | 26.71 ± 0.22 | 1.02 ± 0.12 | 0.00 ± 0.00 | 1228.80 ± 0.00 |
| randomNp1 | 1 | 173.82 ± 2.59 | 138.83 ± 1.69 | 92.55 ± 1.12 | 0.65 ± 0.01 | 0.19 ± 0.02 | 26.24 ± 0.22 | 0.82 ± 0.11 | 123.90 ± 0.06 | 1290.75 ± 0.03 |
| maxmin_sinr | 1 | 145.06 ± 2.62 | 129.19 ± 2.22 | 86.13 ± 1.48 | 0.70 ± 0.01 | 1.54 ± 0.09 | 29.84 ± 0.11 | 0.00 ± 0.01 | 107.46 ± 0.96 | 1282.53 ± 0.48 |
| greedy_oracle | 1 | 231.36 ± 2.84 | 168.20 ± 1.54 | 112.13 ± 1.02 | 0.74 ± 0.01 | 0.71 ± 0.07 | 28.85 ± 0.12 | 0.32 ± 0.06 | 123.16 ± 0.06 | 1290.38 ± 0.03 |
| coverage_greedy | 1 | 203.18 ± 4.06 | 156.28 ± 2.35 | 104.18 ± 1.57 | 0.72 ± 0.01 | 0.94 ± 0.06 | 29.95 ± 0.03 | 0.01 ± 0.01 | 82.03 ± 1.64 | 1269.82 ± 0.82 |
| queue_cov_greedy | 1 | 202.84 ± 4.13 | 156.06 ± 2.39 | 104.04 ± 1.59 | 0.72 ± 0.01 | 0.94 ± 0.06 | 29.94 ± 0.04 | 0.00 ± 0.01 | 84.11 ± 1.52 | 1270.86 ± 0.76 |
| rotate_cov_greedy | 1 | 202.53 ± 4.16 | 155.91 ± 2.42 | 103.94 ± 1.61 | 0.72 ± 0.01 | 0.93 ± 0.06 | 29.96 ± 0.03 | 0.00 ± 0.00 | 86.07 ± 1.42 | 1271.83 ± 0.71 |
| sticky_cov_greedy | 1 | 163.08 ± 3.31 | 134.55 ± 2.18 | 89.70 ± 1.45 | 0.66 ± 0.01 | 0.66 ± 0.03 | 29.73 ± 0.07 | 0.01 ± 0.01 | 4.91 ± 0.24 | 1231.26 ± 0.12 |
| matching | 1 | 186.26 ± 2.67 | 143.88 ± 1.61 | 95.92 ± 1.08 | 0.66 ± 0.01 | 0.09 ± 0.01 | 25.12 ± 0.17 | 1.60 ± 0.15 | 2.75 ± 0.28 | 1230.17 ± 0.14 |
| upper_ls | 1 | 228.22 ± 2.87 | 166.94 ± 1.60 | 111.29 ± 1.06 | 0.74 ± 0.01 | 0.73 ± 0.06 | 28.88 ± 0.12 | 0.21 ± 0.05 | 75.61 ± 0.32 | 1266.61 ± 0.16 |
| upper_sumrate | 1 | 239.71 ± 2.78 | 171.82 ± 1.49 | 114.55 ± 0.99 | 0.75 ± 0.01 | 0.63 ± 0.10 | 27.72 ± 0.17 | 0.85 ± 0.11 | 123.16 ± 0.07 | 1290.38 ± 0.04 |

ST: reference minus policy on the same drops, 95% CI; Holm-corrected over the 192 tests of this file (difference and TOST families); margins: sum rate ±2 % of the reference, reliable ±0.3, owner changes ±2. Verdict = reference is better / worse / equivalent / inconclusive.

| reference | policy | metric | diff [95% CI] | margin | p diff (Holm) | p TOST (Holm) | verdict |
|---|---|---|---|---|---|---|---|
| hybrid | ddqn5k | sum_rate | +51.82 [+51.46, +52.17] | ±4.62 | 0.000 | 1.000 | better |
| hybrid | ddqn5k | reliable | +1.45 [+1.32, +1.58] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | ddqn5k | owner_changes | -0.95 [-1.03, -0.86] | ±2.00 | 0.000 | 0.000 | better |
| hybrid | ddqn15k | sum_rate | +51.81 [+51.48, +52.14] | ±4.62 | 0.000 | 1.000 | better |
| hybrid | ddqn15k | reliable | +1.01 [+0.91, +1.13] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | ddqn15k | owner_changes | -0.70 [-0.77, -0.62] | ±2.00 | 0.000 | 0.000 | better |
| hybrid | ddqn15k_nowarm | sum_rate | +50.51 [+50.13, +50.89] | ±4.62 | 0.000 | 1.000 | better |
| hybrid | ddqn15k_nowarm | reliable | +2.39 [+2.25, +2.54] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | ddqn15k_nowarm | owner_changes | +73.58 [+73.26, +73.89] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | ppo | sum_rate | +48.57 [+48.23, +48.91] | ±4.62 | 0.000 | 1.000 | better |
| hybrid | ppo | reliable | +1.04 [+0.95, +1.12] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | ppo | owner_changes | +85.40 [+85.18, +85.62] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | il | sum_rate | +43.56 [+43.16, +43.95] | ±4.62 | 0.000 | 1.000 | better |
| hybrid | il | reliable | +1.03 [+0.92, +1.14] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | il | owner_changes | -0.42 [-0.49, -0.34] | ±2.00 | 0.000 | 0.000 | better |
| hybrid | round_robin | sum_rate | +52.84 [+52.40, +53.29] | ±4.62 | 0.000 | 1.000 | better |
| hybrid | round_robin | reliable | +2.15 [+1.98, +2.34] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | round_robin | owner_changes | +120.89 [+120.82, +120.96] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | randomNp1 | sum_rate | +57.11 [+56.66, +57.52] | ±4.62 | 0.000 | 1.000 | better |
| hybrid | randomNp1 | reliable | +2.62 [+2.44, +2.80] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | randomNp1 | owner_changes | -3.01 [-3.10, -2.92] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | maxmin_sinr | sum_rate | +85.87 [+84.98, +86.75] | ±4.62 | 0.000 | 1.000 | better |
| hybrid | maxmin_sinr | reliable | -0.98 [-1.11, -0.84] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | maxmin_sinr | owner_changes | +13.44 [+12.48, +14.42] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | greedy_oracle | sum_rate | -0.43 [-0.51, -0.35] | ±4.62 | 0.000 | 0.000 | worse |
| hybrid | greedy_oracle | reliable | +0.01 [-0.03, +0.05] | ±0.30 | 1.000 | 0.000 | equivalent |
| hybrid | greedy_oracle | owner_changes | -2.26 [-2.34, -2.18] | ±2.00 | 0.000 | 1.000 | better |
| hybrid | coverage_greedy | sum_rate | +27.76 [+25.87, +29.69] | ±4.62 | 0.000 | 1.000 | better |
| hybrid | coverage_greedy | reliable | -1.09 [-1.20, -0.98] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | coverage_greedy | owner_changes | +38.86 [+37.22, +40.47] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | queue_cov_greedy | sum_rate | +28.09 [+26.10, +30.08] | ±4.62 | 0.000 | 1.000 | better |
| hybrid | queue_cov_greedy | reliable | -1.08 [-1.19, -0.97] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | queue_cov_greedy | owner_changes | +36.78 [+35.27, +38.28] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | rotate_cov_greedy | sum_rate | +28.40 [+26.40, +30.39] | ±4.62 | 0.000 | 1.000 | better |
| hybrid | rotate_cov_greedy | reliable | -1.10 [-1.20, -0.99] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | rotate_cov_greedy | owner_changes | +34.83 [+33.40, +36.24] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | sticky_cov_greedy | sum_rate | +67.85 [+66.56, +69.16] | ±4.62 | 0.000 | 1.000 | better |
| hybrid | sticky_cov_greedy | reliable | -0.87 [-0.98, -0.75] | ±0.30 | 0.000 | 1.000 | worse |
| hybrid | sticky_cov_greedy | owner_changes | +115.98 [+115.73, +116.24] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | matching | sum_rate | +44.67 [+44.20, +45.13] | ±4.62 | 0.000 | 1.000 | better |
| hybrid | matching | reliable | +3.74 [+3.59, +3.91] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | matching | owner_changes | +118.15 [+117.86, +118.43] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | upper_ls | sum_rate | +2.71 [+2.59, +2.83] | ±4.62 | 0.000 | 0.000 | better |
| hybrid | upper_ls | reliable | -0.02 [-0.07, +0.03] | ±0.30 | 1.000 | 0.000 | equivalent |
| hybrid | upper_ls | owner_changes | +45.28 [+44.95, +45.61] | ±2.00 | 0.000 | 1.000 | worse |
| hybrid | upper_sumrate | sum_rate | -8.78 [-8.90, -8.66] | ±4.62 | 0.000 | 1.000 | worse |
| hybrid | upper_sumrate | reliable | +1.14 [+1.02, +1.26] | ±0.30 | 0.000 | 1.000 | better |
| hybrid | upper_sumrate | owner_changes | -2.27 [-2.35, -2.19] | ±2.00 | 0.000 | 1.000 | better |
| ppo | ddqn5k | sum_rate | +3.25 [+3.06, +3.44] | ±3.65 | 0.000 | 0.005 | better |
| ppo | ddqn5k | reliable | +0.41 [+0.34, +0.49] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ddqn5k | owner_changes | -86.35 [-86.58, -86.12] | ±2.00 | 0.000 | 1.000 | better |
| ppo | ddqn15k | sum_rate | +3.24 [+3.08, +3.40] | ±3.65 | 0.000 | 0.000 | better |
| ppo | ddqn15k | reliable | -0.02 [-0.07, +0.03] | ±0.30 | 1.000 | 0.000 | equivalent |
| ppo | ddqn15k | owner_changes | -86.10 [-86.32, -85.87] | ±2.00 | 0.000 | 1.000 | better |
| ppo | ddqn15k_nowarm | sum_rate | +1.94 [+1.71, +2.16] | ±3.65 | 0.000 | 0.000 | better |
| ppo | ddqn15k_nowarm | reliable | +1.35 [+1.25, +1.46] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ddqn15k_nowarm | owner_changes | -11.83 [-12.23, -11.42] | ±2.00 | 0.000 | 1.000 | better |
| ppo | il | sum_rate | -5.01 [-5.20, -4.82] | ±3.65 | 0.000 | 1.000 | worse |
| ppo | il | reliable | -0.01 [-0.06, +0.04] | ±0.30 | 1.000 | 0.000 | equivalent |
| ppo | il | owner_changes | -85.82 [-86.03, -85.61] | ±2.00 | 0.000 | 1.000 | better |
| ppo | hybrid | sum_rate | -48.57 [-48.91, -48.23] | ±3.65 | 0.000 | 1.000 | worse |
| ppo | hybrid | reliable | -1.04 [-1.12, -0.95] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | hybrid | owner_changes | -85.40 [-85.62, -85.18] | ±2.00 | 0.000 | 1.000 | better |
| ppo | round_robin | sum_rate | +4.27 [+3.99, +4.55] | ±3.65 | 0.000 | 1.000 | better |
| ppo | round_robin | reliable | +1.12 [+0.98, +1.26] | ±0.30 | 0.000 | 1.000 | better |
| ppo | round_robin | owner_changes | +35.49 [+35.27, +35.71] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | randomNp1 | sum_rate | +8.54 [+8.24, +8.82] | ±3.65 | 0.000 | 1.000 | better |
| ppo | randomNp1 | reliable | +1.58 [+1.43, +1.74] | ±0.30 | 0.000 | 1.000 | better |
| ppo | randomNp1 | owner_changes | -88.41 [-88.64, -88.19] | ±2.00 | 0.000 | 1.000 | better |
| ppo | maxmin_sinr | sum_rate | +37.30 [+36.33, +38.26] | ±3.65 | 0.000 | 1.000 | better |
| ppo | maxmin_sinr | reliable | -2.01 [-2.17, -1.85] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | maxmin_sinr | owner_changes | -71.97 [-72.91, -70.97] | ±2.00 | 0.000 | 1.000 | better |
| ppo | greedy_oracle | sum_rate | -49.00 [-49.35, -48.65] | ±3.65 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | reliable | -1.03 [-1.12, -0.93] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | owner_changes | -87.67 [-87.89, -87.43] | ±2.00 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | sum_rate | -20.82 [-22.95, -18.67] | ±3.65 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | reliable | -2.12 [-2.26, -1.98] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | owner_changes | -46.54 [-48.12, -44.99] | ±2.00 | 0.000 | 1.000 | better |
| ppo | queue_cov_greedy | sum_rate | -20.48 [-22.68, -18.27] | ±3.65 | 0.000 | 1.000 | worse |
| ppo | queue_cov_greedy | reliable | -2.11 [-2.25, -1.97] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | queue_cov_greedy | owner_changes | -48.62 [-50.08, -47.16] | ±2.00 | 0.000 | 1.000 | better |
| ppo | rotate_cov_greedy | sum_rate | -20.17 [-22.41, -17.89] | ±3.65 | 0.000 | 1.000 | worse |
| ppo | rotate_cov_greedy | reliable | -2.13 [-2.27, -1.99] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | rotate_cov_greedy | owner_changes | -50.57 [-51.95, -49.22] | ±2.00 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | sum_rate | +19.28 [+17.85, +20.75] | ±3.65 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | reliable | -1.90 [-2.04, -1.76] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | owner_changes | +30.58 [+30.19, +30.97] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | matching | sum_rate | -3.90 [-4.18, -3.63] | ±3.65 | 0.000 | 1.000 | worse |
| ppo | matching | reliable | +2.71 [+2.56, +2.87] | ±0.30 | 0.000 | 1.000 | better |
| ppo | matching | owner_changes | +32.74 [+32.40, +33.08] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | upper_ls | sum_rate | -45.86 [-46.26, -45.47] | ±3.65 | 0.000 | 1.000 | worse |
| ppo | upper_ls | reliable | -1.06 [-1.15, -0.96] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | upper_ls | owner_changes | -40.12 [-40.52, -39.71] | ±2.00 | 0.000 | 1.000 | better |
| ppo | upper_sumrate | sum_rate | -57.35 [-57.66, -57.04] | ±3.65 | 0.000 | 1.000 | worse |
| ppo | upper_sumrate | reliable | +0.10 [+0.03, +0.18] | ±0.30 | 0.039 | 0.000 | better |
| ppo | upper_sumrate | owner_changes | -87.67 [-87.89, -87.45] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ddqn5k | sum_rate | +1.31 [+1.12, +1.51] | ±3.61 | 0.000 | 0.000 | better |
| ddqn15k_nowarm | ddqn5k | reliable | -0.94 [-1.03, -0.86] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | ddqn5k | owner_changes | -74.53 [-74.80, -74.24] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ddqn15k | sum_rate | +1.30 [+1.10, +1.50] | ±3.61 | 0.000 | 0.000 | better |
| ddqn15k_nowarm | ddqn15k | reliable | -1.38 [-1.48, -1.28] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | ddqn15k | owner_changes | -74.27 [-74.55, -73.99] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | ppo | sum_rate | -1.94 [-2.16, -1.71] | ±3.61 | 0.000 | 0.000 | worse |
| ddqn15k_nowarm | ppo | reliable | -1.35 [-1.46, -1.25] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | ppo | owner_changes | +11.83 [+11.42, +12.23] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | il | sum_rate | -6.94 [-7.17, -6.72] | ±3.61 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | il | reliable | -1.36 [-1.46, -1.27] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | il | owner_changes | -74.00 [-74.31, -73.68] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | hybrid | sum_rate | -50.51 [-50.89, -50.13] | ±3.61 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | hybrid | reliable | -2.39 [-2.54, -2.25] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | hybrid | owner_changes | -73.58 [-73.89, -73.26] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | round_robin | sum_rate | +2.34 [+2.08, +2.58] | ±3.61 | 0.000 | 0.000 | better |
| ddqn15k_nowarm | round_robin | reliable | -0.24 [-0.34, -0.14] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | round_robin | owner_changes | +47.32 [+47.04, +47.60] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | randomNp1 | sum_rate | +6.60 [+6.37, +6.83] | ±3.61 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | randomNp1 | reliable | +0.23 [+0.12, +0.34] | ±0.30 | 0.001 | 1.000 | better |
| ddqn15k_nowarm | randomNp1 | owner_changes | -76.59 [-76.87, -76.30] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | maxmin_sinr | sum_rate | +35.36 [+34.44, +36.26] | ±3.61 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | maxmin_sinr | reliable | -3.36 [-3.55, -3.17] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | maxmin_sinr | owner_changes | -60.14 [-61.20, -59.05] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | greedy_oracle | sum_rate | -50.94 [-51.32, -50.55] | ±3.61 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | greedy_oracle | reliable | -2.38 [-2.53, -2.23] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | greedy_oracle | owner_changes | -75.84 [-76.13, -75.54] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | coverage_greedy | sum_rate | -22.75 [-24.88, -20.61] | ±3.61 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | coverage_greedy | reliable | -3.48 [-3.66, -3.30] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | coverage_greedy | owner_changes | -34.71 [-36.58, -32.93] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | queue_cov_greedy | sum_rate | -22.42 [-24.64, -20.23] | ±3.61 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | queue_cov_greedy | reliable | -3.47 [-3.64, -3.29] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | queue_cov_greedy | owner_changes | -36.79 [-38.53, -35.09] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | rotate_cov_greedy | sum_rate | -22.10 [-24.33, -19.87] | ±3.61 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | rotate_cov_greedy | reliable | -3.49 [-3.67, -3.31] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | rotate_cov_greedy | owner_changes | -38.75 [-40.38, -37.17] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | sticky_cov_greedy | sum_rate | +17.35 [+15.92, +18.77] | ±3.61 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | sticky_cov_greedy | reliable | -3.26 [-3.43, -3.08] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | sticky_cov_greedy | owner_changes | +42.41 [+42.18, +42.65] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | matching | sum_rate | -5.84 [-6.07, -5.61] | ±3.61 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | matching | reliable | +1.35 [+1.23, +1.48] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | matching | owner_changes | +44.57 [+44.22, +44.93] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | upper_ls | sum_rate | -47.80 [-48.22, -47.39] | ±3.61 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | upper_ls | reliable | -2.41 [-2.57, -2.26] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | upper_ls | owner_changes | -28.30 [-28.74, -27.86] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k_nowarm | upper_sumrate | sum_rate | -59.29 [-59.62, -58.95] | ±3.61 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | upper_sumrate | reliable | -1.25 [-1.36, -1.15] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k_nowarm | upper_sumrate | owner_changes | -75.84 [-76.15, -75.54] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | ddqn5k | sum_rate | +0.02 [-0.11, +0.14] | ±3.58 | 1.000 | 0.000 | equivalent |
| ddqn15k | ddqn5k | reliable | +0.43 [+0.38, +0.49] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | ddqn5k | owner_changes | -0.25 [-0.30, -0.20] | ±2.00 | 0.000 | 0.000 | better |
| ddqn15k | ddqn15k_nowarm | sum_rate | -1.30 [-1.50, -1.10] | ±3.58 | 0.000 | 0.000 | worse |
| ddqn15k | ddqn15k_nowarm | reliable | +1.38 [+1.28, +1.48] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | ddqn15k_nowarm | owner_changes | +74.27 [+73.99, +74.55] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | sum_rate | -3.24 [-3.40, -3.08] | ±3.58 | 0.000 | 0.001 | worse |
| ddqn15k | ppo | reliable | +0.02 [-0.03, +0.07] | ±0.30 | 1.000 | 0.000 | equivalent |
| ddqn15k | ppo | owner_changes | +86.10 [+85.87, +86.32] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | il | sum_rate | -8.24 [-8.49, -8.01] | ±3.58 | 0.000 | 1.000 | worse |
| ddqn15k | il | reliable | +0.01 [-0.03, +0.05] | ±0.30 | 1.000 | 0.000 | equivalent |
| ddqn15k | il | owner_changes | +0.28 [+0.22, +0.33] | ±2.00 | 0.000 | 0.000 | worse |
| ddqn15k | hybrid | sum_rate | -51.81 [-52.14, -51.48] | ±3.58 | 0.000 | 1.000 | worse |
| ddqn15k | hybrid | reliable | -1.01 [-1.13, -0.91] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | hybrid | owner_changes | +0.70 [+0.62, +0.77] | ±2.00 | 0.000 | 0.000 | worse |
| ddqn15k | round_robin | sum_rate | +1.04 [+0.79, +1.27] | ±3.58 | 0.000 | 0.000 | better |
| ddqn15k | round_robin | reliable | +1.14 [+1.01, +1.27] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | round_robin | owner_changes | +121.59 [+121.56, +121.62] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | randomNp1 | sum_rate | +5.30 [+5.04, +5.56] | ±3.58 | 0.000 | 1.000 | better |
| ddqn15k | randomNp1 | reliable | +1.60 [+1.46, +1.76] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | randomNp1 | owner_changes | -2.32 [-2.38, -2.25] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | maxmin_sinr | sum_rate | +34.06 [+33.14, +34.98] | ±3.58 | 0.000 | 1.000 | better |
| ddqn15k | maxmin_sinr | reliable | -1.99 [-2.17, -1.81] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | maxmin_sinr | owner_changes | +14.13 [+13.18, +15.11] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | sum_rate | -52.24 [-52.58, -51.89] | ±3.58 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | reliable | -1.01 [-1.13, -0.89] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | owner_changes | -1.57 [-1.64, -1.49] | ±2.00 | 0.000 | 0.000 | better |
| ddqn15k | coverage_greedy | sum_rate | -24.05 [-26.15, -21.95] | ±3.58 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | reliable | -2.10 [-2.28, -1.94] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | owner_changes | +39.56 [+37.91, +41.17] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | queue_cov_greedy | sum_rate | -23.72 [-25.92, -21.52] | ±3.58 | 0.000 | 1.000 | worse |
| ddqn15k | queue_cov_greedy | reliable | -2.09 [-2.26, -1.93] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | queue_cov_greedy | owner_changes | +37.48 [+35.95, +38.99] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | rotate_cov_greedy | sum_rate | -23.40 [-25.60, -21.17] | ±3.58 | 0.000 | 1.000 | worse |
| ddqn15k | rotate_cov_greedy | reliable | -2.11 [-2.29, -1.94] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | rotate_cov_greedy | owner_changes | +35.52 [+34.08, +36.92] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | sum_rate | +16.05 [+14.62, +17.50] | ±3.58 | 0.000 | 1.000 | better |
| ddqn15k | sticky_cov_greedy | reliable | -1.88 [-2.04, -1.73] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | owner_changes | +116.68 [+116.44, +116.92] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | matching | sum_rate | -7.14 [-7.41, -6.87] | ±3.58 | 0.000 | 1.000 | worse |
| ddqn15k | matching | reliable | +2.73 [+2.58, +2.89] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | matching | owner_changes | +118.84 [+118.57, +119.11] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | upper_ls | sum_rate | -49.10 [-49.48, -48.72] | ±3.58 | 0.000 | 1.000 | worse |
| ddqn15k | upper_ls | reliable | -1.04 [-1.16, -0.92] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | upper_ls | owner_changes | +45.98 [+45.66, +46.31] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | upper_sumrate | sum_rate | -60.59 [-60.90, -60.28] | ±3.58 | 0.000 | 1.000 | worse |
| ddqn15k | upper_sumrate | reliable | +0.12 [+0.06, +0.19] | ±0.30 | 0.001 | 0.000 | better |
| ddqn15k | upper_sumrate | owner_changes | -1.57 [-1.65, -1.49] | ±2.00 | 0.000 | 0.000 | better |

## s3_val_kappa  (s3, 64 test drops, overrides: evaluation.test_seed=777 evaluation.test_drops=64)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| greedy_oracle | 1 | 232.37 ± 5.23 | 170.57 ± 2.78 | 113.71 ± 1.86 | 0.76 ± 0.01 | 0.78 ± 0.15 | 28.89 ± 0.24 | 0.31 ± 0.12 | 123.26 ± 0.13 | 1290.43 ± 0.07 |
| greedy_sw0p25 | 1 | 231.67 ± 5.22 | 170.27 ± 2.79 | 113.51 ± 1.86 | 0.75 ± 0.01 | 0.77 ± 0.15 | 28.91 ± 0.26 | 0.31 ± 0.13 | 115.21 ± 0.23 | 1286.40 ± 0.11 |
| greedy_sw0p5 | 1 | 228.79 ± 5.27 | 168.95 ± 2.82 | 112.63 ± 1.88 | 0.75 ± 0.01 | 0.71 ± 0.14 | 28.86 ± 0.23 | 0.39 ± 0.15 | 101.89 ± 0.36 | 1279.74 ± 0.18 |
| greedy_sw1 | 1 | 218.05 ± 5.19 | 163.99 ± 2.91 | 109.33 ± 1.94 | 0.74 ± 0.01 | 0.59 ± 0.12 | 28.62 ± 0.30 | 0.44 ± 0.16 | 74.93 ± 0.44 | 1266.26 ± 0.22 |
| greedy_sw2 | 1 | 199.95 ± 5.17 | 155.31 ± 3.04 | 103.54 ± 2.02 | 0.71 ± 0.01 | 0.40 ± 0.08 | 28.31 ± 0.30 | 0.56 ± 0.17 | 44.14 ± 0.41 | 1250.87 ± 0.20 |
| greedy_sw4 | 1 | 186.53 ± 4.95 | 148.02 ± 3.11 | 98.68 ± 2.07 | 0.69 ± 0.01 | 0.28 ± 0.07 | 27.59 ± 0.34 | 0.73 ± 0.22 | 21.54 ± 0.32 | 1239.57 ± 0.16 |
| greedy_sw8 | 1 | 182.09 ± 4.82 | 145.28 ± 3.08 | 96.86 ± 2.05 | 0.68 ± 0.01 | 0.21 ± 0.05 | 26.52 ± 0.39 | 0.77 ± 0.22 | 8.08 ± 0.18 | 1232.84 ± 0.09 |
| sticky_cov_greedy | 1 | 163.97 ± 5.96 | 136.69 ± 4.09 | 91.13 ± 2.73 | 0.67 ± 0.01 | 0.72 ± 0.07 | 29.86 ± 0.09 | 0.02 ± 0.02 | 4.64 ± 0.42 | 1231.12 ± 0.21 |
| coverage_greedy | 1 | 205.69 ± 7.56 | 159.36 ± 4.32 | 106.24 ± 2.88 | 0.73 ± 0.01 | 1.00 ± 0.13 | 29.94 ± 0.05 | 0.02 ± 0.02 | 83.48 ± 3.46 | 1270.54 ± 1.73 |
| matching | 1 | 186.52 ± 5.02 | 146.06 ± 3.05 | 97.37 ± 2.03 | 0.67 ± 0.01 | 0.09 ± 0.03 | 25.25 ± 0.30 | 1.42 ± 0.27 | 2.82 ± 0.54 | 1230.21 ± 0.27 |
| round_robin | 1 | 178.49 ± 4.98 | 143.80 ± 3.29 | 95.86 ± 2.19 | 0.68 ± 0.01 | 0.30 ± 0.07 | 26.86 ± 0.38 | 0.94 ± 0.23 | 0.00 ± 0.00 | 1228.80 ± 0.00 |

## s3_wsweep  (s3, 256 test drops, overrides: -)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ppo_scratch_wx0 | 3 | 189.98 ± 1.94 | 143.71 ± 3.95 | 95.81 ± 2.63 | 0.66 ± 0.02 | 0.17 ± 0.05 | 26.99 ± 0.50 | 0.50 ± 0.30 | 124.16 ± 6.77 | 1290.88 ± 3.38 |
| ppo_scratch_wx0p25 | 3 | 187.84 ± 2.28 | 139.57 ± 1.43 | 93.04 ± 0.95 | 0.63 ± 0.01 | 0.08 ± 0.06 | 24.53 ± 3.03 | 1.61 ± 1.19 | 7.36 ± 13.94 | 1232.48 ± 6.97 |
| ppo_scratch_wx1 | 3 | 184.56 ± 2.27 | 140.08 ± 1.97 | 93.39 ± 1.32 | 0.64 ± 0.01 | 0.10 ± 0.01 | 25.20 ± 0.32 | 1.86 ± 0.07 | 0.20 ± 0.75 | 1228.90 ± 0.37 |
| ppo_scratch_wx2 | 3 | 185.36 ± 4.40 | 139.22 ± 13.64 | 92.81 ± 9.09 | 0.63 ± 0.09 | 0.08 ± 0.07 | 24.20 ± 3.15 | 1.88 ± 0.22 | 0.96 ± 0.65 | 1229.28 ± 0.32 |
| ppo_wx0 | 3 | 187.69 ± 1.00 | 144.40 ± 4.50 | 96.26 ± 3.00 | 0.66 ± 0.03 | 0.24 ± 0.04 | 27.55 ± 1.31 | 0.44 ± 0.01 | 115.13 ± 14.24 | 1286.37 ± 7.12 |
| ppo_wx0p25 | 3 | 184.48 ± 2.68 | 141.55 ± 1.63 | 94.37 ± 1.09 | 0.65 ± 0.02 | 0.19 ± 0.04 | 27.11 ± 1.26 | 0.68 ± 0.08 | 23.29 ± 16.16 | 1240.45 ± 8.08 |
| ppo_wx1 | 3 | 181.65 ± 10.88 | 137.35 ± 9.90 | 91.57 ± 6.60 | 0.62 ± 0.05 | 0.11 ± 0.08 | 24.65 ± 1.39 | 1.38 ± 1.08 | 2.50 ± 4.15 | 1230.05 ± 2.08 |
| ppo_wx2 | 3 | 172.61 ± 5.72 | 132.15 ± 11.98 | 88.10 ± 7.99 | 0.62 ± 0.09 | 0.26 ± 0.26 | 26.41 ± 3.87 | 0.36 ± 0.37 | 6.23 ± 8.14 | 1231.92 ± 4.07 |

## sens_n10  (s2, 256 test drops, overrides: system.N=10)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ppo_n10 | 3 | 28.08 ± 1.68 | 28.05 ± 1.68 | 560.94 ± 33.55 | 0.69 ± 0.04 | 0.41 ± 0.20 | 9.11 ± 0.67 | 0.20 ± 0.12 | 14.34 ± 6.67 | 1234.54 ± 2.67 |
| coverage_greedy | 1 | 32.09 ± 1.26 | 30.89 ± 1.11 | 617.84 ± 22.30 | 0.64 ± 0.01 | 0.61 ± 0.04 | 9.82 ± 0.06 | 0.06 ± 0.04 | 74.44 ± 1.90 | 1258.58 ± 0.76 |
| sticky_cov_greedy | 1 | 24.08 ± 1.13 | 23.97 ± 1.11 | 479.41 ± 22.29 | 0.74 ± 0.01 | 0.69 ± 0.04 | 9.82 ± 0.06 | 0.07 ± 0.04 | 7.69 ± 0.35 | 1231.88 ± 0.14 |
| greedy_oracle | 1 | 39.21 ± 1.01 | 36.57 ± 0.81 | 731.39 ± 16.13 | 0.62 ± 0.01 | 0.14 ± 0.03 | 8.94 ± 0.12 | 0.50 ± 0.08 | 101.84 ± 0.44 | 1269.54 ± 0.17 |
| matching | 1 | 29.53 ± 0.76 | 29.03 ± 0.74 | 580.69 ± 14.73 | 0.64 ± 0.01 | 0.28 ± 0.04 | 8.20 ± 0.16 | 0.87 ± 0.12 | 1.72 ± 0.30 | 1229.49 ± 0.12 |

## sens_n20  (s2, 256 test drops, overrides: system.N=20)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ppo_n20 | 3 | 29.44 ± 5.20 | 29.44 ± 5.20 | 588.89 ± 103.96 | 0.66 ± 0.03 | 0.08 ± 0.02 | 17.18 ± 0.45 | 1.11 ± 0.42 | 30.44 ± 50.62 | 1244.02 ± 25.31 |
| coverage_greedy | 1 | 26.17 ± 0.80 | 26.17 ± 0.80 | 523.33 ± 16.06 | 0.60 ± 0.00 | 0.24 ± 0.03 | 18.34 ± 0.15 | 0.49 ± 0.09 | 79.24 ± 0.97 | 1268.42 ± 0.48 |
| sticky_cov_greedy | 1 | 19.77 ± 0.63 | 19.77 ± 0.63 | 395.42 ± 12.61 | 0.76 ± 0.01 | 0.27 ± 0.03 | 18.36 ± 0.17 | 0.74 ± 0.11 | 16.64 ± 0.37 | 1237.12 ± 0.18 |
| greedy_oracle | 1 | 46.29 ± 1.04 | 46.18 ± 1.03 | 923.66 ± 20.53 | 0.57 ± 0.00 | 0.01 ± 0.00 | 16.27 ± 0.18 | 2.09 ± 0.15 | 108.71 ± 0.29 | 1283.16 ± 0.14 |
| matching | 1 | 34.55 ± 0.70 | 34.41 ± 0.70 | 688.11 ± 13.98 | 0.52 ± 0.01 | 0.01 ± 0.00 | 13.35 ± 0.24 | 3.75 ± 0.21 | 2.94 ± 0.32 | 1230.27 ± 0.16 |

## sens_t256  (s2, 256 test drops, overrides: env.chunk_size=16)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ppo_t256 | 3 | 26.41 ± 4.56 | 26.41 ± 4.56 | 528.19 ± 91.24 | 0.69 ± 0.10 | 0.00 ± 0.00 | 23.58 ± 0.82 | 3.24 ± 1.26 | 41.37 ± 28.33 | 1249.49 ± 14.17 |
| coverage_greedy | 1 | 22.94 ± 0.48 | 22.94 ± 0.48 | 458.86 ± 9.53 | 0.65 ± 0.01 | 0.03 ± 0.01 | 24.36 ± 0.28 | 2.23 ± 0.17 | 189.47 ± 1.51 | 1323.54 ± 0.75 |
| sticky_cov_greedy | 1 | 18.85 ± 0.31 | 18.85 ± 0.31 | 376.98 ± 6.23 | 0.79 ± 0.01 | 0.04 ± 0.01 | 23.91 ± 0.35 | 3.30 ± 0.21 | 43.16 ± 0.93 | 1250.38 ± 0.47 |
| greedy_oracle | 1 | 48.47 ± 1.12 | 48.46 ± 1.12 | 969.23 ± 22.46 | 0.55 ± 0.00 | 0.00 ± 0.00 | 22.91 ± 0.23 | 4.44 ± 0.20 | 226.90 ± 0.43 | 1342.25 ± 0.21 |
| matching | 1 | 32.48 ± 0.63 | 32.44 ± 0.64 | 648.81 ± 12.76 | 0.44 ± 0.01 | 0.01 ± 0.00 | 15.19 ± 0.34 | 9.05 ± 0.28 | 22.34 ± 1.57 | 1239.97 ± 0.79 |

## sens_t64  (s2, 256 test drops, overrides: env.chunk_size=64)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ppo_t64 | 3 | 25.71 ± 2.22 | 25.71 ± 2.22 | 514.17 ± 44.46 | 0.60 ± 0.02 | 0.01 ± 0.00 | 21.88 ± 0.40 | 3.21 ± 1.10 | 26.15 ± 40.67 | 1241.88 ± 20.33 |
| coverage_greedy | 1 | 24.73 ± 0.49 | 24.73 ± 0.49 | 494.59 ± 9.86 | 0.62 ± 0.01 | 0.01 ± 0.01 | 22.55 ± 0.30 | 3.73 ± 0.21 | 45.96 ± 0.38 | 1251.78 ± 0.19 |
| sticky_cov_greedy | 1 | 23.56 ± 0.48 | 23.56 ± 0.48 | 471.29 ± 9.61 | 0.61 ± 0.01 | 0.01 ± 0.01 | 21.50 ± 0.39 | 5.18 ± 0.25 | 6.14 ± 0.22 | 1231.87 ± 0.11 |
| greedy_oracle | 1 | 34.89 ± 0.90 | 34.89 ± 0.90 | 697.75 ± 18.10 | 0.55 ± 0.00 | 0.00 ± 0.00 | 21.15 ± 0.27 | 4.77 ± 0.21 | 51.81 ± 0.19 | 1254.70 ± 0.09 |
| matching | 1 | 37.16 ± 0.76 | 37.06 ± 0.76 | 741.14 ± 15.17 | 0.40 ± 0.01 | 0.00 ± 0.00 | 13.55 ± 0.26 | 8.36 ± 0.25 | 2.71 ± 0.20 | 1230.16 ± 0.10 |

## speed_test_ped  (s2, 256 test drops, overrides: mobility.speed_kmh_min=2 mobility.speed_kmh_max=10)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ppo_ped | 3 | 27.84 ± 5.47 | 27.84 ± 5.47 | 556.72 ± 109.32 | 0.68 ± 0.15 | 0.02 ± 0.01 | 25.12 ± 1.08 | 3.52 ± 1.13 | 23.61 ± 37.51 | 1240.61 ± 18.75 |
| ppo_veh | 3 | 26.51 ± 1.26 | 26.51 ± 1.26 | 530.17 ± 25.14 | 0.72 ± 0.03 | 0.02 ± 0.00 | 25.15 ± 0.77 | 3.19 ± 0.33 | 18.52 ± 32.59 | 1238.06 ± 16.30 |
| ppo | 10 | 27.77 ± 0.82 | 27.77 ± 0.82 | 555.37 ± 16.47 | 0.69 ± 0.01 | 0.02 ± 0.00 | 24.96 ± 0.18 | 3.50 ± 0.20 | 13.40 ± 4.72 | 1235.50 ± 2.36 |
| coverage_greedy | 1 | 24.76 ± 0.53 | 24.76 ± 0.53 | 495.16 ± 10.55 | 0.67 ± 0.01 | 0.04 ± 0.02 | 25.56 ± 0.24 | 3.21 ± 0.19 | 82.83 ± 1.16 | 1270.21 ± 0.58 |
| sticky_cov_greedy | 1 | 22.24 ± 0.42 | 22.24 ± 0.42 | 444.74 ± 8.34 | 0.76 ± 0.01 | 0.04 ± 0.02 | 25.62 ± 0.27 | 3.71 ± 0.21 | 15.67 ± 0.45 | 1236.64 ± 0.22 |
| greedy_oracle | 1 | 42.77 ± 1.02 | 42.77 ± 1.02 | 855.32 ± 20.42 | 0.56 ± 0.00 | 0.00 ± 0.00 | 24.26 ± 0.22 | 4.32 ± 0.21 | 106.35 ± 0.34 | 1281.97 ± 0.17 |

ST: reference minus policy on the same drops, 95% CI; Holm-corrected over the 15 tests of this file (difference and TOST families); margins: sum rate ±2 % of the reference, reliable ±0.3, owner changes ±2. Verdict = reference is better / worse / equivalent / inconclusive.

| reference | policy | metric | diff [95% CI] | margin | p diff (Holm) | p TOST (Holm) | verdict |
|---|---|---|---|---|---|---|---|
| ppo | ppo_ped | sum_rate | -0.07 [-0.21, +0.08] | ±0.56 | 0.359 | 0.000 | equivalent |
| ppo | ppo_ped | reliable | -0.16 [-0.25, -0.08] | ±0.30 | 0.000 | 0.008 | worse |
| ppo | ppo_ped | owner_changes | -10.21 [-10.43, -9.99] | ±2.00 | 0.000 | 1.000 | better |
| ppo | ppo_veh | sum_rate | +1.26 [+1.16, +1.36] | ±0.56 | 0.000 | 1.000 | better |
| ppo | ppo_veh | reliable | -0.19 [-0.24, -0.13] | ±0.30 | 0.000 | 0.001 | worse |
| ppo | ppo_veh | owner_changes | -5.12 [-5.30, -4.95] | ±2.00 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | sum_rate | +3.01 [+2.71, +3.32] | ±0.56 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | reliable | -0.60 [-0.71, -0.50] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | owner_changes | -69.43 [-70.53, -68.33] | ±2.00 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | sum_rate | +5.53 [+5.17, +5.90] | ±0.56 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | reliable | -0.67 [-0.80, -0.52] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | owner_changes | -2.27 [-2.78, -1.77] | ±2.00 | 0.000 | 1.000 | better |
| ppo | greedy_oracle | sum_rate | -15.00 [-15.54, -14.47] | ±0.56 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | reliable | +0.70 [+0.54, +0.86] | ±0.30 | 0.000 | 1.000 | better |
| ppo | greedy_oracle | owner_changes | -92.94 [-93.29, -92.60] | ±2.00 | 0.000 | 1.000 | better |

## speed_test_veh  (s2, 256 test drops, overrides: mobility.speed_kmh_min=60 mobility.speed_kmh_max=120)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ppo_ped | 3 | 25.27 ± 4.41 | 25.27 ± 4.41 | 505.41 ± 88.22 | 0.65 ± 0.14 | 0.00 ± 0.00 | 22.55 ± 1.84 | 3.26 ± 1.21 | 37.98 ± 55.53 | 1247.79 ± 27.76 |
| ppo_veh | 3 | 23.50 ± 0.32 | 23.50 ± 0.32 | 469.95 ± 6.48 | 0.69 ± 0.02 | 0.00 ± 0.00 | 22.49 ± 1.56 | 2.89 ± 0.34 | 32.13 ± 46.23 | 1244.87 ± 23.12 |
| ppo | 10 | 24.60 ± 0.89 | 24.60 ± 0.89 | 492.07 ± 17.80 | 0.66 ± 0.01 | 0.00 ± 0.00 | 22.10 ± 0.35 | 3.22 ± 0.20 | 25.11 ± 6.37 | 1241.35 ± 3.19 |
| coverage_greedy | 1 | 21.94 ± 0.47 | 21.94 ± 0.47 | 438.88 ± 9.38 | 0.65 ± 0.01 | 0.01 ± 0.01 | 22.77 ± 0.31 | 2.67 ± 0.18 | 96.67 ± 0.65 | 1277.13 ± 0.32 |
| sticky_cov_greedy | 1 | 19.33 ± 0.34 | 19.33 ± 0.34 | 386.65 ± 6.77 | 0.72 ± 0.01 | 0.01 ± 0.01 | 21.86 ± 0.42 | 4.12 ± 0.22 | 19.54 ± 0.47 | 1238.57 ± 0.23 |
| greedy_oracle | 1 | 39.22 ± 1.03 | 39.22 ± 1.03 | 784.40 ± 20.64 | 0.54 ± 0.00 | 0.00 ± 0.00 | 21.15 ± 0.23 | 4.74 ± 0.20 | 110.47 ± 0.26 | 1284.04 ± 0.13 |

ST: reference minus policy on the same drops, 95% CI; Holm-corrected over the 15 tests of this file (difference and TOST families); margins: sum rate ±2 % of the reference, reliable ±0.3, owner changes ±2. Verdict = reference is better / worse / equivalent / inconclusive.

| reference | policy | metric | diff [95% CI] | margin | p diff (Holm) | p TOST (Holm) | verdict |
|---|---|---|---|---|---|---|---|
| ppo | ppo_ped | sum_rate | -0.67 [-0.78, -0.55] | ±0.49 | 0.000 | 1.000 | worse |
| ppo | ppo_ped | reliable | -0.45 [-0.56, -0.35] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | ppo_ped | owner_changes | -12.87 [-13.13, -12.62] | ±2.00 | 0.000 | 1.000 | better |
| ppo | ppo_veh | sum_rate | +1.11 [+1.03, +1.18] | ±0.49 | 0.000 | 1.000 | better |
| ppo | ppo_veh | reliable | -0.39 [-0.47, -0.32] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | ppo_veh | owner_changes | -7.02 [-7.21, -6.84] | ±2.00 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | sum_rate | +2.66 [+2.45, +2.89] | ±0.49 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | reliable | -0.67 [-0.85, -0.49] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | owner_changes | -71.56 [-72.23, -70.90] | ±2.00 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | sum_rate | +5.27 [+4.95, +5.60] | ±0.49 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | reliable | +0.24 [+0.00, +0.48] | ±0.30 | 0.052 | 1.000 | inconclusive |
| ppo | sticky_cov_greedy | owner_changes | +5.57 [+5.00, +6.12] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | sum_rate | -14.62 [-15.16, -14.08] | ±0.49 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | reliable | +0.95 [+0.70, +1.19] | ±0.30 | 0.000 | 1.000 | better |
| ppo | greedy_oracle | owner_changes | -85.36 [-85.74, -84.99] | ±2.00 | 0.000 | 1.000 | better |

## x1_test  (s3, 256 test drops, overrides: physical.access=same_resource)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ddqn15k | 1 | 51.18 ± 0.70 | 51.18 ± 0.70 | 1023.68 ± 14.06 | 0.67 ± 0.00 | 0.35 ± 0.02 | 28.66 ± 0.13 | 0.38 ± 0.07 | 102.69 ± 0.30 | 1280.14 ± 0.15 |
| ppo | 1 | 51.03 ± 0.75 | 51.03 ± 0.75 | 1020.65 ± 14.98 | 0.74 ± 0.00 | 0.43 ± 0.02 | 28.90 ± 0.12 | 0.33 ± 0.06 | 24.71 ± 0.46 | 1241.15 ± 0.23 |
| coverage_greedy | 1 | 48.27 ± 1.44 | 48.27 ± 1.44 | 965.36 ± 28.72 | 0.75 ± 0.00 | 0.56 ± 0.01 | 29.77 ± 0.06 | 0.05 ± 0.03 | 97.57 ± 1.01 | 1277.59 ± 0.51 |
| sticky_cov_greedy | 1 | 40.03 ± 1.17 | 40.03 ± 1.17 | 800.56 ± 23.43 | 0.83 ± 0.00 | 0.59 ± 0.01 | 29.50 ± 0.10 | 0.06 ± 0.03 | 21.58 ± 0.37 | 1239.59 ± 0.19 |
| greedy_oracle | 1 | 71.35 ± 0.77 | 71.35 ± 0.77 | 1427.03 ± 15.47 | 0.66 ± 0.00 | 0.13 ± 0.02 | 27.92 ± 0.17 | 1.01 ± 0.11 | 115.20 ± 0.16 | 1286.40 ± 0.08 |
| matching | 1 | 56.62 ± 0.58 | 56.62 ± 0.58 | 1132.34 ± 11.68 | 0.75 ± 0.00 | 0.02 ± 0.00 | 24.04 ± 0.16 | 2.58 ± 0.16 | 3.12 ± 0.27 | 1230.36 ± 0.14 |

ST: reference minus policy on the same drops, 95% CI; Holm-corrected over the 30 tests of this file (difference and TOST families); margins: sum rate ±2 % of the reference, reliable ±0.3, owner changes ±2. Verdict = reference is better / worse / equivalent / inconclusive.

| reference | policy | metric | diff [95% CI] | margin | p diff (Holm) | p TOST (Holm) | verdict |
|---|---|---|---|---|---|---|---|
| ppo | ddqn15k | sum_rate | -0.15 [-0.33, +0.03] | ±1.02 | 0.204 | 0.000 | equivalent |
| ppo | ddqn15k | reliable | +0.24 [+0.17, +0.32] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ddqn15k | owner_changes | -77.98 [-78.52, -77.46] | ±2.00 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | sum_rate | +2.76 [+1.72, +3.77] | ±1.02 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | reliable | -0.87 [-0.98, -0.77] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | owner_changes | -72.87 [-74.11, -71.64] | ±2.00 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | sum_rate | +11.00 [+10.14, +11.86] | ±1.02 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | reliable | -0.59 [-0.70, -0.49] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | owner_changes | +3.13 [+2.67, +3.60] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | sum_rate | -20.32 [-20.68, -19.97] | ±1.02 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | reliable | +0.98 [+0.87, +1.11] | ±0.30 | 0.000 | 1.000 | better |
| ppo | greedy_oracle | owner_changes | -90.49 [-90.97, -90.01] | ±2.00 | 0.000 | 1.000 | better |
| ppo | matching | sum_rate | -5.58 [-5.97, -5.20] | ±1.02 | 0.000 | 1.000 | worse |
| ppo | matching | reliable | +4.86 [+4.67, +5.05] | ±0.30 | 0.000 | 1.000 | better |
| ppo | matching | owner_changes | +21.59 [+21.00, +22.16] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | sum_rate | +0.15 [-0.03, +0.33] | ±1.02 | 0.204 | 0.000 | equivalent |
| ddqn15k | ppo | reliable | -0.24 [-0.32, -0.17] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | owner_changes | +77.98 [+77.46, +78.52] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | sum_rate | +2.92 [+1.86, +3.96] | ±1.02 | 0.000 | 1.000 | better |
| ddqn15k | coverage_greedy | reliable | -1.11 [-1.22, -1.00] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | owner_changes | +5.11 [+3.99, +6.22] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | sum_rate | +11.16 [+10.31, +12.00] | ±1.02 | 0.000 | 1.000 | better |
| ddqn15k | sticky_cov_greedy | reliable | -0.84 [-0.95, -0.73] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | owner_changes | +81.11 [+80.66, +81.53] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | sum_rate | -20.17 [-20.51, -19.83] | ±1.02 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | reliable | +0.74 [+0.64, +0.86] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | greedy_oracle | owner_changes | -12.51 [-12.88, -12.15] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | matching | sum_rate | -5.43 [-5.77, -5.10] | ±1.02 | 0.000 | 1.000 | worse |
| ddqn15k | matching | reliable | +4.62 [+4.43, +4.81] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | matching | owner_changes | +99.56 [+99.22, +99.90] | ±2.00 | 0.000 | 1.000 | worse |

## x2_test  (s3, 256 test drops, overrides: reconfiguration.w_reconf=0)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ddqn15k | 1 | 179.35 ± 2.65 | 139.56 ± 1.68 | 93.04 ± 1.12 | 0.65 ± 0.01 | 0.28 ± 0.03 | 27.66 ± 0.19 | 0.32 ± 0.07 | 122.20 ± 0.09 | 1289.90 ± 0.04 |
| ppo | 1 | 187.18 ± 2.69 | 145.73 ± 1.63 | 97.15 ± 1.09 | 0.67 ± 0.01 | 0.28 ± 0.03 | 28.13 ± 0.17 | 0.26 ± 0.05 | 110.09 ± 0.20 | 1283.85 ± 0.10 |
| coverage_greedy | 1 | 203.18 ± 4.06 | 156.28 ± 2.35 | 104.18 ± 1.57 | 0.72 ± 0.01 | 0.94 ± 0.06 | 29.95 ± 0.03 | 0.01 ± 0.01 | 82.03 ± 1.64 | 1269.82 ± 0.82 |
| sticky_cov_greedy | 1 | 163.08 ± 3.31 | 134.55 ± 2.18 | 89.70 ± 1.45 | 0.66 ± 0.01 | 0.66 ± 0.03 | 29.73 ± 0.07 | 0.01 ± 0.01 | 4.91 ± 0.24 | 1231.26 ± 0.12 |
| greedy_oracle | 1 | 231.36 ± 2.84 | 168.20 ± 1.54 | 112.13 ± 1.02 | 0.74 ± 0.01 | 0.71 ± 0.07 | 28.85 ± 0.12 | 0.32 ± 0.06 | 123.16 ± 0.06 | 1290.38 ± 0.03 |
| matching | 1 | 191.37 ± 2.63 | 146.87 ± 1.57 | 97.91 ± 1.04 | 0.67 ± 0.01 | 0.12 ± 0.01 | 25.26 ± 0.22 | 0.93 ± 0.11 | 119.09 ± 0.18 | 1288.34 ± 0.09 |

ST: reference minus policy on the same drops, 95% CI; Holm-corrected over the 30 tests of this file (difference and TOST families); margins: sum rate ±2 % of the reference, reliable ±0.3, owner changes ±2. Verdict = reference is better / worse / equivalent / inconclusive.

| reference | policy | metric | diff [95% CI] | margin | p diff (Holm) | p TOST (Holm) | verdict |
|---|---|---|---|---|---|---|---|
| ppo | ddqn15k | sum_rate | +7.83 [+7.52, +8.12] | ±3.74 | 0.000 | 1.000 | better |
| ppo | ddqn15k | reliable | +0.47 [+0.36, +0.59] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ddqn15k | owner_changes | -12.11 [-12.31, -11.91] | ±2.00 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | sum_rate | -16.00 [-18.09, -13.87] | ±3.74 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | reliable | -1.82 [-1.98, -1.67] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | owner_changes | +28.06 [+26.43, +29.67] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | sum_rate | +24.10 [+22.70, +25.54] | ±3.74 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | reliable | -1.60 [-1.75, -1.45] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | owner_changes | +105.18 [+104.83, +105.53] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | sum_rate | -44.18 [-44.49, -43.87] | ±3.74 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | reliable | -0.72 [-0.84, -0.61] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | owner_changes | -13.06 [-13.27, -12.86] | ±2.00 | 0.000 | 1.000 | better |
| ppo | matching | sum_rate | -4.19 [-4.46, -3.94] | ±3.74 | 0.000 | 1.000 | worse |
| ppo | matching | reliable | +2.87 [+2.68, +3.07] | ±0.30 | 0.000 | 1.000 | better |
| ppo | matching | owner_changes | -8.99 [-9.27, -8.71] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | ppo | sum_rate | -7.83 [-8.12, -7.52] | ±3.59 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | reliable | -0.47 [-0.59, -0.36] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | owner_changes | +12.11 [+11.91, +12.31] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | sum_rate | -23.83 [-26.01, -21.63] | ±3.59 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | reliable | -2.29 [-2.47, -2.11] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | owner_changes | +40.17 [+38.51, +41.79] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | sum_rate | +16.27 [+14.77, +17.78] | ±3.59 | 0.000 | 1.000 | better |
| ddqn15k | sticky_cov_greedy | reliable | -2.07 [-2.24, -1.89] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | owner_changes | +117.29 [+117.02, +117.56] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | sum_rate | -52.01 [-52.44, -51.57] | ±3.59 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | reliable | -1.20 [-1.32, -1.06] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | owner_changes | -0.96 [-1.06, -0.85] | ±2.00 | 0.000 | 0.000 | better |
| ddqn15k | matching | sum_rate | -12.02 [-12.32, -11.72] | ±3.59 | 0.000 | 1.000 | worse |
| ddqn15k | matching | reliable | +2.39 [+2.21, +2.59] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | matching | owner_changes | +3.11 [+2.92, +3.31] | ±2.00 | 0.000 | 1.000 | worse |

## x3_test  (s3, 256 test drops, overrides: reconfiguration.w_reconf=2)

| policy | n | sum_rate | sum_rate_capped | tput_capped_mbps | jfi | p5_rate | reliable | never | owner_changes | total_ctrl_kbps |
|---|---|---|---|---|---|---|---|---|---|---|
| ddqn15k | 1 | 173.53 ± 2.57 | 137.77 ± 1.68 | 91.84 ± 1.12 | 0.65 ± 0.01 | 0.35 ± 0.03 | 27.77 ± 0.21 | 0.19 ± 0.05 | 120.37 ± 0.22 | 1288.99 ± 0.11 |
| ppo | 1 | 168.55 ± 2.64 | 136.97 ± 1.98 | 91.31 ± 1.32 | 0.68 ± 0.01 | 0.91 ± 0.08 | 28.73 ± 0.15 | 0.19 ± 0.05 | 102.04 ± 0.43 | 1279.82 ± 0.21 |
| coverage_greedy | 1 | 203.18 ± 4.06 | 156.28 ± 2.35 | 104.18 ± 1.57 | 0.72 ± 0.01 | 0.94 ± 0.06 | 29.95 ± 0.03 | 0.01 ± 0.01 | 82.03 ± 1.64 | 1269.82 ± 0.82 |
| sticky_cov_greedy | 1 | 163.08 ± 3.31 | 134.55 ± 2.18 | 89.70 ± 1.45 | 0.66 ± 0.01 | 0.66 ± 0.03 | 29.73 ± 0.07 | 0.01 ± 0.01 | 4.91 ± 0.24 | 1231.26 ± 0.12 |
| greedy_oracle | 1 | 231.36 ± 2.84 | 168.20 ± 1.54 | 112.13 ± 1.02 | 0.74 ± 0.01 | 0.71 ± 0.07 | 28.85 ± 0.12 | 0.32 ± 0.06 | 123.16 ± 0.06 | 1290.38 ± 0.03 |
| matching | 1 | 186.64 ± 2.63 | 144.44 ± 1.58 | 96.29 ± 1.05 | 0.66 ± 0.01 | 0.08 ± 0.01 | 25.11 ± 0.14 | 1.86 ± 0.16 | 0.00 ± 0.00 | 1228.80 ± 0.00 |

ST: reference minus policy on the same drops, 95% CI; Holm-corrected over the 30 tests of this file (difference and TOST families); margins: sum rate ±2 % of the reference, reliable ±0.3, owner changes ±2. Verdict = reference is better / worse / equivalent / inconclusive.

| reference | policy | metric | diff [95% CI] | margin | p diff (Holm) | p TOST (Holm) | verdict |
|---|---|---|---|---|---|---|---|
| ppo | ddqn15k | sum_rate | -4.98 [-5.40, -4.55] | ±3.37 | 0.000 | 1.000 | worse |
| ppo | ddqn15k | reliable | +0.96 [+0.84, +1.09] | ±0.30 | 0.000 | 1.000 | better |
| ppo | ddqn15k | owner_changes | -18.33 [-18.79, -17.85] | ±2.00 | 0.000 | 1.000 | better |
| ppo | coverage_greedy | sum_rate | -34.62 [-36.73, -32.47] | ±3.37 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | reliable | -1.22 [-1.37, -1.07] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | coverage_greedy | owner_changes | +20.01 [+18.39, +21.64] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | sum_rate | +5.48 [+4.07, +6.93] | ±3.37 | 0.000 | 1.000 | better |
| ppo | sticky_cov_greedy | reliable | -1.00 [-1.14, -0.86] | ±0.30 | 0.000 | 1.000 | worse |
| ppo | sticky_cov_greedy | owner_changes | +97.13 [+96.62, +97.65] | ±2.00 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | sum_rate | -62.81 [-63.22, -62.39] | ±3.37 | 0.000 | 1.000 | worse |
| ppo | greedy_oracle | reliable | -0.12 [-0.22, -0.02] | ±0.30 | 0.018 | 0.007 | worse |
| ppo | greedy_oracle | owner_changes | -21.11 [-21.54, -20.69] | ±2.00 | 0.000 | 1.000 | better |
| ppo | matching | sum_rate | -18.08 [-18.49, -17.67] | ±3.37 | 0.000 | 1.000 | worse |
| ppo | matching | reliable | +3.62 [+3.49, +3.75] | ±0.30 | 0.000 | 1.000 | better |
| ppo | matching | owner_changes | +102.04 [+101.61, +102.47] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | sum_rate | +4.98 [+4.55, +5.40] | ±3.47 | 0.000 | 1.000 | better |
| ddqn15k | ppo | reliable | -0.96 [-1.09, -0.84] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | ppo | owner_changes | +18.33 [+17.85, +18.79] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | sum_rate | -29.64 [-31.70, -27.56] | ±3.47 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | reliable | -2.18 [-2.39, -1.98] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | coverage_greedy | owner_changes | +38.34 [+36.73, +39.98] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | sum_rate | +10.45 [+9.06, +11.85] | ±3.47 | 0.000 | 1.000 | better |
| ddqn15k | sticky_cov_greedy | reliable | -1.96 [-2.16, -1.76] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | sticky_cov_greedy | owner_changes | +115.46 [+115.09, +115.80] | ±2.00 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | sum_rate | -57.83 [-58.28, -57.37] | ±3.47 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | reliable | -1.08 [-1.25, -0.92] | ±0.30 | 0.000 | 1.000 | worse |
| ddqn15k | greedy_oracle | owner_changes | -2.78 [-3.02, -2.56] | ±2.00 | 0.000 | 1.000 | better |
| ddqn15k | matching | sum_rate | -13.11 [-13.51, -12.71] | ±3.47 | 0.000 | 1.000 | worse |
| ddqn15k | matching | reliable | +2.66 [+2.49, +2.82] | ±0.30 | 0.000 | 1.000 | better |
| ddqn15k | matching | owner_changes | +120.37 [+120.14, +120.58] | ±2.00 | 0.000 | 1.000 | worse |

## latency (one drop, 128 decisions per frame, budget 10 ms)

- frame_budget_ms: 10.00
- decisions_per_frame: 128
- cpu: x86_64
- torch_threads: 21
- cuda_network_frame_ms_mean: 556.04
- cuda_network_frame_ms_p99: 576.13
- cuda_network_decision_us_mean: 4344.07
- cuda_hybrid_frame_ms_mean: 732.41
- cuda_hybrid_frame_ms_p99: 781.49
- cuda_hybrid_decision_us_mean: 5721.94
- cuda_coverage_greedy_frame_ms_mean: 499.54
- cuda_coverage_greedy_frame_ms_p99: 505.00
- cuda_coverage_greedy_decision_us_mean: 3902.65
- cuda_greedy_frame_ms_mean: 456.31
- cuda_greedy_frame_ms_p99: 467.53
- cuda_greedy_decision_us_mean: 3564.92
- cuda_matching_frame_ms_mean: 483.02
- cuda_matching_frame_ms_p99: 505.68
- cuda_matching_decision_us_mean: 3773.61
- macs_linear: 13285248
- macs_attention: 691200
- macs_total: 13976448
- flops_total: 27952896
- params: 499919
- cuda_fp32_b1_forward_us_mean: 1291.49
- cuda_fp32_b1_us_per_decision: 1291.49
- cuda_fp32_b32_forward_us_mean: 1339.42
- cuda_fp32_b32_us_per_decision: 41.86
- cuda_fp32_b256_forward_us_mean: 1312.03
- cuda_fp32_b256_us_per_decision: 5.13
- cuda_fp16_b1_forward_us_mean: 1854.26
- cuda_fp16_b1_us_per_decision: 1854.26
- cuda_fp16_b32_forward_us_mean: 1884.60
- cuda_fp16_b32_us_per_decision: 58.89
- cuda_fp16_b256_forward_us_mean: 1867.41
- cuda_fp16_b256_us_per_decision: 7.29
- cpu_network_frame_ms_mean: 330.80
- cpu_network_frame_ms_p99: 336.77
- cpu_network_decision_us_mean: 2584.40
- cpu_hybrid_frame_ms_mean: 404.25
- cpu_hybrid_frame_ms_p99: 409.88
- cpu_hybrid_decision_us_mean: 3158.23
- cpu_coverage_greedy_frame_ms_mean: 207.69
- cpu_coverage_greedy_frame_ms_p99: 209.78
- cpu_coverage_greedy_decision_us_mean: 1622.55
- cpu_greedy_frame_ms_mean: 187.96
- cpu_greedy_frame_ms_p99: 191.60
- cpu_greedy_decision_us_mean: 1468.40
- cpu_matching_frame_ms_mean: 200.20
- cpu_matching_frame_ms_p99: 202.21
- cpu_matching_decision_us_mean: 1564.04
- cpu_fp32_b1_forward_us_mean: 1173.61
- cpu_fp32_b1_us_per_decision: 1173.61
- cpu_fp32_b32_forward_us_mean: 5355.18
- cpu_fp32_b32_us_per_decision: 167.35
- cpu_fp32_b256_forward_us_mean: 51711.56
- cpu_fp32_b256_us_per_decision: 202.00
