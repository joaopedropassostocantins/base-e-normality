# Summary

Digits per series: 1,000,000. Null replicates per base: 48. Tests per series: 11 (chi2 of k-blocks for k = 1..8, KS of the orbit, autocorrelation, longest run of 0).

| base | constant | role | digit frequencies (Parry) | max z | min Holm p | verdict |
|---|---|---|---|---|---|---|
| e | inv_e_minus_1 | positive_control | 0.0000 (0.4039) / 1.0000 (0.3922) / 0.0000 (0.2039) | 27424257.00 | 0 | rejects beta-normality |
| e | ln2 | test | 0.4037 (0.4039) / 0.3923 (0.3922) / 0.2040 (0.2039) | 0.18 | 1 | consistent with beta-normality |
| e | pi | test | 0.4040 (0.4039) / 0.3923 (0.3922) / 0.2038 (0.2039) | -0.34 | 1 | consistent with beta-normality |
| e | sqrt2 | test | 0.4030 (0.4039) / 0.3926 (0.3922) / 0.2044 (0.2039) | 1.66 | 0.53 | consistent with beta-normality |
| phi | e | test | 0.7234 (0.7236) / 0.2766 (0.2764) | -0.26 | 1 | consistent with beta-normality |
| phi | inv_phi3_minus_1 | positive_control | 0.6667 (0.7236) / 0.3333 (0.2764) | 885571.94 | 0 | rejects beta-normality |
| phi | ln2 | test | 0.7239 (0.7236) / 0.2761 (0.2764) | 1.43 | 0.845 | consistent with beta-normality |
| phi | pi | test | 0.7236 (0.7236) / 0.2764 (0.2764) | -0.22 | 1 | consistent with beta-normality |
| phi | sqrt2 | test | 0.7235 (0.7236) / 0.2765 (0.2764) | 0.76 | 1 | consistent with beta-normality |
| pi | e | test | 0.3696 (0.3698) / 0.3019 (0.3021) / 0.2881 (0.2875) / 0.0404 (0.0407) | -0.04 | 1 | consistent with beta-normality |
| pi | ln2 | test | 0.3702 (0.3698) / 0.3013 (0.3021) / 0.2877 (0.2875) / 0.0407 (0.0407) | -0.06 | 1 | consistent with beta-normality |
| pi | sqrt2 | test | 0.3691 (0.3698) / 0.3023 (0.3021) / 0.2882 (0.2875) / 0.0404 (0.0407) | 0.20 | 1 | consistent with beta-normality |
| sqrt5 | e | test | 0.5422 (0.5421) / 0.3741 (0.3740) / 0.0837 (0.0839) | 0.25 | 1 | consistent with beta-normality |
| sqrt5 | ln2 | test | 0.5421 (0.5421) / 0.3740 (0.3740) / 0.0839 (0.0839) | 1.93 | 0.297 | consistent with beta-normality |
| sqrt5 | pi | test | 0.5420 (0.5421) / 0.3741 (0.3740) / 0.0840 (0.0839) | 0.69 | 1 | consistent with beta-normality |
| sqrt5 | sqrt2 | test | 0.5424 (0.5421) / 0.3738 (0.3740) / 0.0838 (0.0839) | 1.61 | 0.594 | consistent with beta-normality |
