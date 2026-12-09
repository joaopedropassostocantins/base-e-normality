# base-e-normality

Certified beta-expansions of mathematical constants in non-integer bases,
with a calibrated battery of statistical tests of beta-normality. The main
question: do the digits of pi in base e (digits 0, 1, 2) behave like a
typical point of the Parry measure?

**Status: v0.3, open for review.** Paper draft in preparation (see `paper/PLAN.md`). Issues and pull requests are welcome,
especially on the statistics and on prior literature (docs/literature.md).

## New in v0.3

* **Figures for the paper** (`paper/figures/`): five reproducible figures, each with
  script, PDF, PNG, caption and numerical checks.
* **Logical audit** (`docs/audit.md`): a non-normal witness, sum of e^(-k^2), satisfies
  every property established here for pi, so none of them, alone or together, implies
  normality. Verified in code (`scripts/audit_counterexample.py`, test included).
* **Manuscript plan and missions** (`paper/PLAN.md`, `docs/missions.md`) and rules for
  automated agents (`AGENTS.md`).

## New in v0.2 (details: docs/results-v0.2.md)

* **PSLQ:** no BBP-type formula for pi in bases e, e^2, e^3 with periods up
  to 16 (degree 1) or 8 (degrees 1 and 2); every such integer relation has
  Euclidean norm above about 10^23 (72 cases, 700 and 875 digits; the
  original BBP formula in base 16 is recovered as a control).
* **Lean 4:** the periodicity lemma (eventually periodic digits imply
  x in Q(beta)) and its corollary for algebraic bases, compiled in CI
  against Mathlib v4.36.0 without `sorry` (`lean/`).
* **LIL pilot at 4x10^6 digits:** 16 series in bases e, pi, phi, sqrt(5);
  all within the Brownian null; no difference between algebraic and
  transcendental bases (Welch p = 0.21). 10^8 digits is out of reach of the
  current quadratic engine (about 33 hours and 18 GB per series).

## Results (v0.1)

10^6 digits per series, 48 random reals per base as Monte Carlo null,
11 tests per series, Holm correction. Full table: `results/summary.md`.

| base | constants tested | outcome |
|---|---|---|
| e | pi, sqrt(2), ln(2) | consistent with beta-normality (min Holm p >= 0.53) |
| pi | e, sqrt(2), ln(2) | consistent with beta-normality (min Holm p = 1) |
| phi (Pisot) | pi, e, sqrt(2), ln(2) | consistent with beta-normality (min Holm p >= 0.84) |
| sqrt(5) (algebraic, not Pisot) | pi, e, sqrt(2), ln(2) | consistent with beta-normality (min Holm p >= 0.29) |
| e, phi | positive controls 1/(e-1), 1/(phi^3-1) | rejected, as they must be (p ~ 0) |

Digit frequencies of pi in base e over 10^6 digits: 0.4040 / 0.3923 / 0.2038,
against the Parry values 0.4039 / 0.3922 / 0.2039.

These are numerical observations about finite prefixes. They are not a
proof of normality, which is open for every one of these constants in every
base.

## What is certified

* `src/betanorm/engine.py` computes greedy beta-expansions in fixed point
  with n log2(beta) + 512 bits. The block algorithm certifies every block
  (fallback to the one-digit-at-a-time reference near digit boundaries) and
  is tested to agree digit by digit with the reference.
* The first 102 digits of pi in base e and of e in base pi agree with OEIS
  A050948 and A050949 (`tests/test_engine.py`).
* SHA-256 hashes of every digit array are in `results/digits/SHA256SUMS`.

## Reproduce

```
pip install -r requirements.txt
python -m pytest -q tests
python scripts/run_experiment.py --n 1000000 --null-reps 48 --workers 2
python scripts/analyze.py results
python scripts/free_spiral.py 20000
```

The full run takes about 15 minutes on two cores; it resumes where it
stopped if interrupted.

## Repository map

* `src/betanorm/`: engine (expansions), parry (invariant measure and
  cylinder probabilities), stats (tests), constants (design).
* `scripts/`: experiment runner, analysis, free-spiral test.
* `docs/geometry.md`: the spiral, circle and sphere picture made precise,
  including the Pisot collapse of phi^n mod 1.
* `docs/research-program.md`: obstructions, rigorous periodicity results
  (unconditional and conditional on Schanuel's conjecture), next cycles.
* `docs/literature.md`: references and novelty check.
* `paper/outline.md`: outline of an expository article.
* `lean/`: Lean 4 formalization (Mathlib), built by `.github/workflows/lean.yml`.
* `docs/audit.md`: what the repository does and does not establish.
* `paper/`: manuscript plan and figures; `docs/missions.md`, `docs/agent-log.md`: work plan and log.
* `scripts/pslq_bbp.py`, `scripts/lil_study.py`: v0.2 experiments.

## Resumo em português

Este repositório calcula, com certificação, um milhão de dígitos de π, *e*,
√2 e ln 2 nas bases *e*, π, φ e √5, e testa se as frequências de blocos
seguem a medida de Parry (normalidade em base não inteira). Até 10⁶ dígitos,
nenhum teste rejeita a normalidade das constantes, ao passo que os controles
positivos (números com expansão periódica) são rejeitados. Os primeiros
dígitos conferem com as sequências A050948 e A050949 do OEIS. Os resultados
constituem evidência numérica, não prova. O programa de pesquisa
(docs/research-program.md) separa o que é demonstrável hoje, por exemplo
que a expansão de √2 na base *e* não é eventualmente periódica, do que
depende da conjectura de Schanuel ou permanece em aberto.

## License and citation

Code: MIT (`LICENSE`). Data and texts: CC BY 4.0 (`LICENSE-DATA.md`).
Citation metadata: `CITATION.cff`.
