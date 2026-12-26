# Return analysis (from the stored per-drop test rates)


## Mean frame return G = U - 0.0 N_chg, s1_test

- upper_ls: 93.65 ± 1.42
- greedy_oracle: 88.92 ± 1.41
- ppo: 82.90 ± 0.88
- ddqn15k: 80.21 ± 0.48
- ddqn5k: 79.78 ± 0.67
- rotate_cov_greedy: 77.47 ± 0.87
- hybrid: 71.69 ± 0.28
- queue_cov_greedy: 71.29 ± 0.89
- matching: 69.86 ± 1.68
- il: 69.53 ± 0.25
- coverage_greedy: 69.45 ± 1.02
- sticky_cov_greedy: 68.81 ± 0.89
- upper_sumrate: 67.12 ± 1.87
- randomNp1: 56.47 ± 1.73
- round_robin: 56.44 ± 1.81
- maxmin_sinr: 41.64 ± 4.14

## Mean frame return G = U - 0.5 N_chg, s2_test

- upper_ls: 73.09 ± 1.32
- hybrid: 72.35 ± 1.18
- rainbow: 70.38 ± 2.55
- ppo: 66.64 ± 3.95
- ddqn15k_nowarm: 63.83 ± 9.20
- sticky_cov_greedy: 59.94 ± 0.86
- matching: 59.89 ± 1.81
- il: 59.64 ± 0.40
- round_robin: 56.44 ± 1.81
- greedy_oracle: 36.60 ± 1.35
- rotate_cov_greedy: 34.90 ± 0.93
- ddqn15k: 28.28 ± 1.16
- ddqn5k: 28.07 ± 1.84
- coverage_greedy: 24.84 ± 1.08
- queue_cov_greedy: 18.70 ± 0.96
- upper_sumrate: 12.27 ± 1.84
- maxmin_sinr: 2.71 ± 3.99
- randomNp1: -2.38 ± 1.72

## Mean frame return G = U - 0.5 N_chg, s3_test

- upper_ls: 248.42 ± 2.81
- matching: 237.89 ± 2.77
- upper_sumrate: 234.20 ± 2.87
- round_robin: 232.75 ± 2.71
- hybrid: 228.14 ± 0.34
- greedy_oracle: 227.47 ± 2.83
- ppo: 222.37 ± 5.78
- coverage_greedy: 219.49 ± 3.55
- queue_cov_greedy: 218.20 ± 3.70
- sticky_cov_greedy: 218.05 ± 3.26
- rotate_cov_greedy: 217.07 ± 3.73
- ddqn15k_nowarm: 212.72 ± 22.43
- il: 183.96 ± 0.21
- ddqn15k: 178.44 ± 0.49
- ddqn5k: 178.11 ± 1.03
- randomNp1: 170.58 ± 2.60
- maxmin_sinr: 149.39 ± 2.56

## S2 cost sweep: mean frame return at each omega_X (PPO trained at that omega vs best rule)

- omega_X=0.0: PPO(trained at it) 83.60 ± 2.30 | best rule greedy_oracle 88.92 | local search 89.40
- omega_X=0.25: PPO(trained at it) 71.27 ± 6.36 | best rule greedy_sw4 80.24 | local search 81.24
- omega_X=0.5: PPO(trained at it) 66.64 ± 3.95 | best rule greedy_sw4 79.68 | local search 73.09
- omega_X=1.0: PPO(trained at it) 32.79 ± 11.44 | best rule greedy_sw8 78.82 | local search 56.79
- omega_X=2.0: PPO(trained at it) 13.42 ± 21.14 | best rule greedy_sw8 78.47 | local search 24.18

## Mean frame return G = U - 0.0 N_chg, s1_extra

- greedy_oracle: 88.92 ± 1.41
- ppo: 82.90 ± 0.88
- ppo_scratch: 81.26 ± 1.79
- rainbow: 75.48 ± 4.31
- matching: 69.86 ± 1.68
- coverage_greedy: 69.45 ± 1.02
- sticky_cov_greedy: 68.81 ± 0.89

## Mean frame return G = U - 0.5 N_chg, s2_extra

- ppo_scratch: 72.71 ± 1.68
- rainbow: 69.15 ± 2.45
- ppo: 66.64 ± 3.95
- ddqn15k_nowarm: 63.83 ± 9.20
- sticky_cov_greedy: 59.94 ± 0.86
- matching: 59.89 ± 1.81
- greedy_oracle: 36.60 ± 1.35
- coverage_greedy: 24.84 ± 1.08

## Mean frame return G = U - 0.5 N_chg, s3_extra

- matching: 237.89 ± 2.77
- ppo_scratch: 233.35 ± 3.13
- greedy_oracle: 227.47 ± 2.83
- ppo: 222.37 ± 5.78
- coverage_greedy: 219.49 ± 3.55
- sticky_cov_greedy: 218.05 ± 3.26
- ddqn15k_nowarm: 212.72 ± 22.43
- rainbow: 203.38 ± 11.07

## Mean frame return G = U - 0.5 N_chg, s3_switch

- greedy_sw1: 236.56 ± 2.78
- greedy_sw0p5: 234.10 ± 2.83
- greedy_sw2: 233.44 ± 2.75
- greedy_sw8: 232.36 ± 2.72
- greedy_sw0p25: 230.70 ± 2.83
- greedy_sw4: 230.63 ± 2.68

## Mean frame return G = U - 0.5 N_chg, s2_retsel

- ppo_scratch_rs: 78.25 ± 1.62
- ppo_rs: 77.27 ± 2.30
- hybrid_rs: 73.39 ± 0.72
- il_rs: 61.22 ± 1.30
- sticky_cov_greedy: 59.94 ± 0.86
- matching: 59.89 ± 1.81
- greedy_oracle: 36.60 ± 1.35
- coverage_greedy: 24.84 ± 1.08

## Mean frame return G = U - 0.5 N_chg, s2_scoresel

- ppo_scratch_rs: 72.79 ± 1.73
- hybrid_rs: 72.35 ± 1.18
- ppo_rs: 62.13 ± 15.85
- il_rs: 59.48 ± 0.46

## Mean frame return G = U - 0.5 N_chg, s3_retsel

- ppo_scratch_rs: 239.17 ± 0.71
- ppo_rs: 237.92 ± 3.84
- matching: 237.89 ± 2.77
- hybrid_rs: 229.76 ± 0.89
- greedy_oracle: 227.47 ± 2.83
- coverage_greedy: 219.49 ± 3.55
- sticky_cov_greedy: 218.05 ± 3.26
- il_rs: 184.99 ± 0.69

## Mean frame return G = U - 0.5 N_chg, s3_scoresel

- ppo_scratch_rs: 232.23 ± 5.19
- hybrid_rs: 228.14 ± 0.34
- ppo_rs: 227.26 ± 5.78
- il_rs: 184.04 ± 0.39

## kappa chosen on the 64 validation drops (s2), test return of the chosen kappa

- omega_X=0.0: best on validation greedy_sw0p25 (G_val 89.77) -> test G 88.33 ± 1.39
- omega_X=0.25: best on validation greedy_sw4 (G_val 81.77) -> test G 80.24 ± 1.31
- omega_X=0.5: best on validation greedy_sw4 (G_val 81.24) -> test G 79.68 ± 1.32
- omega_X=1.0: best on validation greedy_sw4 (G_val 80.18) -> test G 78.56 ± 1.32
- omega_X=2.0: best on validation greedy_sw8 (G_val 79.81) -> test G 78.47 ± 1.28

## kappa chosen on the 64 validation drops (s3), test return of the chosen kappa

- omega_X=0.0: best on validation greedy_sw0p25 (G_val 286.28) -> test G 285.27 ± 2.84
- omega_X=0.25: best on validation greedy_sw0p5 (G_val 259.24) -> test G 258.20 ± 2.85
- omega_X=0.5: best on validation greedy_sw1 (G_val 237.34) -> test G 236.56 ± 2.78
- omega_X=1.0: best on validation greedy_sw8 (G_val 229.12) -> test G 228.52 ± 2.73
- omega_X=2.0: best on validation greedy_sw8 (G_val 221.44) -> test G 220.85 ± 2.76

## Paired return differences (A minus B, same test drops, bootstrap 95% CI)

- s1: ppo_scratch - greedy_oracle: -7.66 ± 0.60 (p = 0.0002)
- s1: ppo - greedy_oracle: -6.01 ± 0.60 (p = 0.0002)
- s2: ppo_scratch - greedy_sw4: -6.97 ± 0.53 (p = 0.0002)
- s2: hybrid - greedy_sw4: -7.33 ± 0.47 (p = 0.0002)
- s2: rainbow - greedy_sw4: -10.53 ± 0.43 (p = 0.0002)
- s2: ppo_scratch - rainbow: +3.56 ± 0.29 (p = 0.0002)
- s3: ppo_scratch - matching: -4.53 ± 0.27 (p = 0.0002)
- s3: ppo_scratch - greedy_sw1: -3.21 ± 0.39 (p = 0.0002)
- s3: ppo_scratch - rainbow: +29.97 ± 0.22 (p = 0.0002)
- s3: hybrid - greedy_sw1: -8.42 ± 0.14 (p = 0.0002)

## S3 change-cost sweep (return-selected PPO, kappa chosen on validation at each omega_X)

- omega_X=0.0: ppo=244.8  ppo_scratch=247.3  matching=247.5  round_robin=232.8  greedy_oracle=286.0  coverage_greedy=258.5  sticky_cov_greedy=220.4  kappa=285.3  | ppo_scratch - greedy_oracle: -38.69 ± 0.39 (p=0.0002)
- omega_X=0.25: ppo=236.1  ppo_scratch=240.7  matching=238.0  round_robin=232.8  greedy_oracle=256.7  coverage_greedy=239.0  sticky_cov_greedy=219.2  kappa=258.2  | ppo_scratch - greedy_oracle: -16.05 ± 0.46 (p=0.0002)
- omega_X=0.5: ppo=237.9  ppo_scratch=239.2  matching=237.9  round_robin=232.8  greedy_oracle=227.5  coverage_greedy=219.5  sticky_cov_greedy=218.1  kappa=236.6  | ppo_scratch - matching: +1.28 ± 0.33 (p=0.0002)
- omega_X=1.0: ppo=234.1  ppo_scratch=236.2  matching=237.9  round_robin=232.8  greedy_oracle=169.0  coverage_greedy=180.5  sticky_cov_greedy=215.7  kappa=228.5  | ppo_scratch - matching: -1.64 ± 0.30 (p=0.0002)
- omega_X=2.0: ppo=218.1  ppo_scratch=235.5  matching=237.9  round_robin=232.8  greedy_oracle=52.0  coverage_greedy=102.6  sticky_cov_greedy=211.1  kappa=220.9  | ppo_scratch - matching: -2.41 ± 0.32 (p=0.0002)

## Reliable users for other thresholds (R_th bit/s/Hz, eta), S2 and S3


### s2_test

| policy | R_th 0.25, eta 0.5 | R_th 0.25, eta 0.7 | R_th 0.25, eta 0.9 | R_th 0.5, eta 0.5 | R_th 0.5, eta 0.7 | R_th 0.5, eta 0.9 | R_th 1.0, eta 0.5 | R_th 1.0, eta 0.7 | R_th 1.0, eta 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| coverage_greedy | 25.6 | 24.8 | 23.8 | 25.3 | 24.0 | 21.1 | 4.6 | 3.0 | 1.2 |
| ddqn15k | 25.4 | 24.5 | 22.7 | 24.4 | 22.5 | 13.2 | 8.0 | 5.8 | 3.4 |
| ddqn15k_nowarm | 24.2 | 23.4 | 21.4 | 23.2 | 22.0 | 14.8 | 11.5 | 8.2 | 4.7 |
| greedy_oracle | 24.1 | 23.6 | 20.4 | 23.6 | 22.4 | 13.7 | 13.4 | 11.7 | 9.6 |
| hybrid | 24.3 | 23.5 | 21.4 | 23.1 | 21.3 | 15.2 | 10.5 | 7.4 | 4.1 |
| il | 25.5 | 25.2 | 24.5 | 24.9 | 23.8 | 17.9 | 3.0 | 1.5 | 0.8 |
| matching | 21.3 | 20.0 | 17.6 | 17.4 | 15.4 | 12.7 | 11.8 | 10.3 | 8.8 |
| ppo | 25.3 | 24.6 | 23.1 | 24.5 | 23.3 | 15.8 | 9.4 | 7.1 | 4.6 |
| sticky_cov_greedy | 25.7 | 25.3 | 24.6 | 24.9 | 23.4 | 19.1 | 3.3 | 1.6 | 0.8 |

### s3_test

| policy | R_th 0.25, eta 0.5 | R_th 0.25, eta 0.7 | R_th 0.25, eta 0.9 | R_th 0.5, eta 0.5 | R_th 0.5, eta 0.7 | R_th 0.5, eta 0.9 | R_th 1.0, eta 0.5 | R_th 1.0, eta 0.7 | R_th 1.0, eta 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| coverage_greedy | 30.0 | 29.9 | 29.9 | 30.0 | 29.9 | 29.3 | 27.6 | 26.7 | 25.0 |
| ddqn15k | 29.1 | 28.7 | 27.0 | 28.7 | 27.8 | 23.9 | 25.6 | 23.8 | 21.1 |
| ddqn15k_nowarm | 28.2 | 27.5 | 25.6 | 27.4 | 26.5 | 23.4 | 25.7 | 23.9 | 21.0 |
| greedy_oracle | 29.3 | 29.1 | 28.5 | 29.1 | 28.9 | 27.5 | 27.6 | 26.8 | 25.8 |
| hybrid | 29.3 | 29.1 | 28.5 | 29.1 | 28.9 | 27.5 | 27.6 | 26.8 | 25.7 |
| il | 28.5 | 28.2 | 26.9 | 28.3 | 27.8 | 24.6 | 25.2 | 23.8 | 21.8 |
| matching | 27.3 | 26.4 | 24.7 | 26.4 | 25.1 | 23.6 | 24.9 | 23.8 | 22.2 |
| ppo | 28.8 | 28.5 | 26.8 | 28.5 | 27.8 | 23.2 | 25.6 | 23.1 | 20.1 |
| sticky_cov_greedy | 30.0 | 30.0 | 29.4 | 30.0 | 29.7 | 26.8 | 27.0 | 25.1 | 21.5 |
