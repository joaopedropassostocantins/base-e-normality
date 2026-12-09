#!/usr/bin/env python3
"""Generate the compact review table from the preserved PSLQ JSONL."""
import argparse
import itertools
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render(raw):
    groups = defaultdict(list)
    keys = set()
    controls = []
    for row in raw:
        if row["case"] == "control b=16":
            controls.append(row)
            continue
        mat = re.fullmatch(r"b=e\^([123])", row["case"])
        if mat is None:
            raise ValueError(f"Unrecognized case: {row['case']}")
        key = (int(mat[1]), row["smax"], row["a"])
        if key in keys:
            raise ValueError(f"Repeated case: {key}")
        keys.add(key)
        estimates = []
        for precision in (700, 875):
            run = row[f"dps_{precision}"]
            if run["relation"] is not None or not run["bound_reached"]:
                raise ValueError(f"Updated dataset; inspect {key} at {precision}")
            estimates.append(run["log10_bound"])
        groups[key[:2]].append(tuple(estimates))
    expected = {(r, s, a) for r, s in itertools.product(range(1, 4), (1, 2))
                for a in range(1, 17 if s == 1 else 9)}
    if keys != expected or len(controls) != 1 or not all(
        controls[0][f"dps_{p}"]["relation_verified"] for p in (200, 250)
    ):
        raise ValueError("Missing design cases or failed base-16 positive control")
    lines = [r"\begin{tabular}{lrrrr}", r"\toprule",
             r"Base & Max. degree & Cases & 700 digits & 875 digits \\",
             r"\midrule"]
    for (r, s), estimates in sorted(groups.items()):
        lo, hi = (min(col) for col in zip(*estimates))
        lines.append(fr"$\mathrm{{e}}^{r}$ & {s} & {len(estimates)} & {lo:.2f} & {hi:.2f} \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "results/pslq_bbp.jsonl")
    parser.add_argument("--output", type=Path, default=ROOT / "paper/tables/pslq.tex")
    a = parser.parse_args()
    with a.input.open(encoding="utf-8") as f:
        output = render(json.loads(line) for line in f if line.strip())
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(output, encoding="utf-8")


if __name__ == "__main__":
    main()
