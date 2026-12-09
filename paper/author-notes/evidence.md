# Internal data checkpoints — Section 5

- The block engine uses threshold guard margins, plus a fixed-point
  fallback and spare precision. It does not expose directed enclosures
  for the named constants and propagate these at every digit, including
  the fallback. Describe the published arrays as computed and checked,
  not as formally interval-certified. In particular, a guard on the
  fast path alone does not certify the entire million-digit prefix.
- Preserve results/digits/SHA256SUMS. The hash is over array bytes,
  not the ZIP/NPZ container. Reproduction should target a new output
  directory. Do not conflate a hash match with an exact-digit proof.
- Calibration draws uniform initial points in each base and follows
  the same greedy map, so the null has dependencies. In the stored
  summaries the Holm correction was applied to z-based normal-tail
  approximations, not to empirical ranks. The empirical p-value
  resolution is 1/(M+1) before adjustment. At the archived M=48
  that is 1/49, so Holm-adjusted empirical results cannot reach the
  1% threshold. No p-value is a probability of normality. A displayed
  zero for a control reflects numerical underflow of the approximation,
  not exact zero. Controls test sensitivity to gross departures.
- The one-million-digit run uses eleven statistics per series. Overlap
  among block windows and reuse of simulation estimates are further
  reasons to avoid exact frequentist claims. Figure 3 is descriptive;
  the benchmark is Parry, not a uniform distribution on digit labels.
- LIL and discrepancy: the stored window begins around 10,000 digits,
  scale is estimated by batch means, and a Brownian maximum is a
  finite-window reference. Figure 4 dashed lines are asymptotic scale
  guides, not finite-sample acceptance bounds. No inference of equality
  of profiles or proven LIL for π follows from this pilot.
- The expected frequencies and observed sample numbers to quote are
  in results/summary.md, pilot values in results/lil_summary.md, and
  free-orbit diagnostics in results/free_spiral.json. State whether an
  orbit starts at π or its normalization π/e².
