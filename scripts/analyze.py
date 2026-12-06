"""
Turn results/raw.jsonl into p-values and a summary table.

For each base, the Monte Carlo null (random reals) gives the mean and
standard deviation of every statistic. Each series gets, per test:
  * an empirical p-value  (1 + #{null >= obs}) / (M + 1)
  * a z-based p-value     P(Z >= (obs - mean_null) / sd_null)
and Holm-adjusted z-based p-values across the tests of that series.

Outputs: results/summary.csv, results/summary.md, results/summary.json
"""
from __future__ import annotations

import json
import os
import sys
from collections import defaultdict

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from betanorm.stats import TESTS, acf_stat, holm, normal_sf  # noqa: E402

RES = sys.argv[1] if len(sys.argv) > 1 else "results"


def main():
    recs = [json.loads(line) for line in open(os.path.join(RES, "raw.jsonl"))]
    null = defaultdict(list)
    series = []
    for r in recs:
        (null[r["base"]] if r["kind"] == "null" else series).append(r)

    # autocorrelation statistic needs the null mean of each lag
    acf_mean = {b: np.mean([r["acf"] for r in rs], axis=0) for b, rs in null.items()}
    for r in recs:
        r["acf_stat"] = acf_stat(r["acf"], acf_mean[r["base"]], r["n"])

    rows = []
    for s in sorted(series, key=lambda r: (r["base"], r["label"])):
        nb = null[s["base"]]
        pz, pe, zs = {}, {}, {}
        for t in TESTS:
            vals = np.array([r[t] for r in nb], dtype=float)
            mu, sd = vals.mean(), vals.std(ddof=1)
            z = (s[t] - mu) / sd if sd > 0 else (0.0 if s[t] == mu else np.inf)
            zs[t] = float(z)
            pz[t] = normal_sf(z)
            pe[t] = (1 + int(np.sum(vals >= s[t]))) / (len(vals) + 1)
        adj = holm(pz)
        role = "positive_control" if s["label"].startswith("inv_") else "test"
        rows.append({
            "base": s["base"], "constant": s["label"], "role": role, "n": s["n"],
            "null_reps": len(nb), "inadmissible_blocks": s["inadmissible"],
            "digit_freq": s["digit_freq"], "parry_freq": s["parry_freq"],
            "entropy_rate_k8": round(s["entropy_rate"]["8"], 5),
            "ln_beta": round(s["ln_beta"], 5),
            "z": {t: round(v, 3) for t, v in zs.items()},
            "p_empirical": pe, "p_z": pz, "p_holm": adj,
            "min_p_holm": min(adj.values()),
            "first_digits": s["first_digits"], "sha256": s["sha256"],
        })

    with open(os.path.join(RES, "summary.json"), "w") as fh:
        json.dump(rows, fh, indent=1)

    with open(os.path.join(RES, "summary.csv"), "w") as fh:
        fh.write("base,constant,role,n,null_reps,inadmissible," + ",".join(f"z_{t}" for t in TESTS)
                 + ",min_p_holm\n")
        for r in rows:
            fh.write(f"{r['base']},{r['constant']},{r['role']},{r['n']},{r['null_reps']},"
                     f"{r['inadmissible_blocks']}," + ",".join(str(r['z'][t]) for t in TESTS)
                     + f",{r['min_p_holm']:.4g}\n")

    with open(os.path.join(RES, "summary.md"), "w") as fh:
        fh.write("# Summary\n\n")
        fh.write(f"Digits per series: {rows[0]['n']:,}. Null replicates per base: "
                 f"{rows[0]['null_reps']}. Tests per series: {len(TESTS)} "
                 "(chi2 of k-blocks for k = 1..8, KS of the orbit, autocorrelation, longest run of 0).\n\n")
        fh.write("| base | constant | role | digit frequencies (Parry) | max z | min Holm p | verdict |\n")
        fh.write("|---|---|---|---|---|---|---|\n")
        for r in rows:
            freq = " / ".join(f"{a:.4f} ({b:.4f})" for a, b in zip(r["digit_freq"], r["parry_freq"]))
            zmax = max(r["z"].values())
            verdict = "rejects beta-normality" if r["min_p_holm"] < 0.01 else "consistent with beta-normality"
            zs = "inf" if not np.isfinite(zmax) else f"{zmax:.2f}"
            fh.write(f"| {r['base']} | {r['constant']} | {r['role']} | {freq} | {zs} | "
                     f"{r['min_p_holm']:.3g} | {verdict} |\n")
    print(open(os.path.join(RES, "summary.md")).read())


if __name__ == "__main__":
    main()
