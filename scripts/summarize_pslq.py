"""Summarize results/pslq_bbp.jsonl into results/pslq_summary.md."""
import json

rows = [json.loads(line) for line in open("results/pslq_bbp.jsonl")]
lines = ["# PSLQ search for BBP-type formulas for pi in base e^r", "",
         "Each row: basis x = [pi, 1, S(a, j, s) for j = 1..a and s <= s_max], "
         "S(a, j, s) = sum_k b^(-k) / (a k + j)^s. No relation means PSLQ terminated with the "
         "stated lower bound on the Euclidean norm of every integer relation "
         "(bound at the lower precision; the run at 1.25x precision agreed and gave a larger bound).", "",
         "| base | period a | s max | n | relation found | verified | log10 norm bound (700 / 875 digits) |",
         "|---|---|---|---|---|---|---|"]
any_rel = []
for r in rows:
    keys = sorted(k for k in r if k.startswith("dps_"))
    d0, d1 = r[keys[0]], r[keys[1]]
    found = bool(d0["relation"]) or bool(d1["relation"])
    ver = d0["relation_verified"] and d1["relation_verified"]
    if found and not r["case"].startswith("control"):
        any_rel.append(r)
    b = f"{d0['log10_bound']} / {d1['log10_bound']}" if not found else "-"
    lines.append(f"| {r['case']} | {r['a']} | {r['smax']} | {d0['n']} | {'yes' if found else 'no'} | "
                 f"{'yes' if ver else '-'} | {b} |")
tests = [r for r in rows if not r["case"].startswith("control")]
lines += ["", f"Cases in base e^r: {len(tests)}. Relations found: {len(any_rel)}."]
open("results/pslq_summary.md", "w").write("\n".join(lines) + "\n")
print("\n".join(lines[-3:]))
mins = {}
for r in tests:
    k = sorted(x for x in r if x.startswith("dps_"))[0]
    mins.setdefault((r["case"], r["smax"]), []).append((r["a"], r[k]["log10_bound"]))
for k, v in mins.items():
    print(k, "min log10 bound", min(b for _, b in v), "at a =", [a for a, b in v if b == min(b for _, b in v)])
