# LIL and discrepancy decay (n = 4,000,000 digits per series)

Null (Brownian) distribution of the LIL ratio over N in [1e4, n], 200 simulations: 5% 0.621, median 0.935, 95% 1.352, 99% 1.676.

| base | type | series | max LIL ratio (all digits) | min p | decay exponent gamma | sqrt(N) D_N at end |
|---|---|---|---|---|---|---|
| e | transcendental | pi | 0.958 | 0.428 | -0.522 | 1.273 |
| e | transcendental | sqrt2 | 1.155 | 0.164 | -0.418 | 0.766 |
| e | transcendental | random00 | 1.02 | 0.308 | -0.465 | 0.983 |
| e | transcendental | random01 | 0.774 | 0.751 | -0.647 | 0.531 |
| pi | transcendental | e | 1.313 | 0.075 | -0.533 | 0.685 |
| pi | transcendental | sqrt2 | 1.247 | 0.124 | -0.426 | 1.136 |
| pi | transcendental | random00 | 1.034 | 0.303 | -0.589 | 0.811 |
| pi | transcendental | random01 | 1.168 | 0.159 | -0.528 | 0.699 |
| phi | algebraic (Pisot) | pi | 0.963 | 0.423 | -0.505 | 1.583 |
| phi | algebraic (Pisot) | sqrt2 | 0.844 | 0.647 | -0.432 | 0.783 |
| phi | algebraic (Pisot) | random00 | 0.929 | 0.512 | -0.364 | 1.023 |
| phi | algebraic (Pisot) | random01 | 0.679 | 0.891 | -0.46 | 1.446 |
| sqrt5 | algebraic (not Pisot) | pi | 1.023 | 0.308 | -0.47 | 1.025 |
| sqrt5 | algebraic (not Pisot) | sqrt2 | 1.341 | 0.060 | -0.568 | 0.517 |
| sqrt5 | algebraic (not Pisot) | random00 | 1.088 | 0.219 | -0.442 | 0.882 |
| sqrt5 | algebraic (not Pisot) | random01 | 1.349 | 0.060 | -0.514 | 1.315 |

Mean decay exponent: transcendental bases -0.516 (sd 0.079, 8 series), algebraic bases -0.469 (sd 0.061, 8 series).
