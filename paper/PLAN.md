# Manuscript plan (version 1)

Target: The American Mathematical Monthly (expository article, English only,
double-anonymous review, articles generally 6 to 20 pages, LaTeX with the official
Monthly template and style file, submission through Editorial Manager).

Working title: *Counting in Nats: What Base e Can and Cannot Do*.

Thesis: why e is the natural base (one nat per digit), what can be proved today about
writing numbers in base e, and exactly where the normality of pi remains open.

## Structure (about 18 pages)

| Section | Pages | Content | Source in this repository |
|---|---|---|---|
| 1. Why base e | 2 | radix economy; one nat per digit; entropy ln(beta) | known results (cite) |
| 2. Writing numbers in base e | 3 | greedy expansions, digits 0/1/2, Parry measure; 3 = 10.0200112...; integers have infinite expansions | `src/betanorm`, `tests/` (OEIS A050948/A050949) |
| 3. What can be proved | 3 | periodicity lemma; sqrt(2) in base e; conditional result for pi (Schanuel); witness sum e^(-k^2): non-periodic and non-normal | `lean/`, `docs/research-program.md`, `docs/audit.md` |
| 4. Two spirals | 3 | free versus pruned spiral; Pisot collapse; loxodrome, hairy ball, Hopf lift | `docs/geometry.md`, Figures 1, 2, 5 |
| 5. A million digits | 3 | certified engine; tests with Monte Carlo null and controls; LIL pilot | `results/`, Figures 3, 4 |
| 6. Searching for a BBP formula | 2 | PSLQ: no relation below about 10^23 (10^64 in the high-precision rerun); why this closes the Bailey-Crandall route at small height | `results/pslq_summary.md` (as a table) |
| 7. Open problems | 1 | normality; e^n mod 1; ln 2 not in Q(e); complex bases | `docs/research-program.md` |
| References, appendix | 1+ | reproducibility, hashes, Lean statements | `results/digits/SHA256SUMS`, `lean/` |

## Figures

`paper/figures/fig1` to `fig5` (scripts, PDF, PNG, captions). The PSLQ results appear as a
table, not a figure.

## Rules

* Every number in the text traces to a file in `results/` or to a script; every theorem
  either cites a reference or points to the Lean file or a proof in the text.
* Evidence is never called proof (see `docs/audit.md`).
* Anonymity: no author name, affiliation, repository URL or GitHub user in the
  submitted PDF; the data link is replaced by "[link withheld for anonymous review]".
* Disclose AI assistance according to the publisher's current policy (Taylor & Francis).

## Modules

M1 skeleton and bibliography; M2 technical core (sections 2, 3, 6); M3 narrative
(sections 1, 4, 7); M4 data and figures (section 5); M5 adversarial review;
M6 submission package (stop before submitting). See `docs/missions.md`.
