# Rules for agents working on this repository

## Integrity (non-negotiable)

1. Never invent data, numbers, references, quotations, DOIs or theorem names. Every number
   comes from `results/` or from a script in this repository that you ran; every
   reference is verified against a primary source.
2. Evidence is never proof. Read `docs/audit.md`. Do not write that pi is normal, or that
   any computation supports a proof of normality.
3. Do not modify `results/` or `src/` without a test that shows the change is correct,
   and never rewrite published digits or hashes.
4. Lean: a theorem counts only when the CI workflow `lean` is green, the build log has no
   `sorry`, and `#print axioms` shows only `propext`, `Classical.choice`, `Quot.sound`.

## Workflow

* Branch `paper-v1`; one commit per mission; messages say what changed and how it was
  verified. Push after each commit.
* Before each commit: `python -m pytest -q tests`.
* Keep `docs/missions.md` (status) and `docs/agent-log.md` (dated entries: done,
  verification, assumptions, blockers) up to date.
* If blocked, record the blocker and the assumption you would make, then continue with
  the next mission. Do not wait for a reply.

## Actions that need a human (never do them yourself)

Submitting the paper; submitting to OEIS; opening pull requests to Mathlib or any other
project; posting anywhere; creating accounts; deleting branches, files or history on the
remote; changing repository settings or visibility; any payment.

## Anonymity

The manuscript must not contain author names, affiliations, the repository URL or the
GitHub user name. Use "[link withheld for anonymous review]".

## Environment notes

* Python: `pip install -r requirements.txt`; scripts are run from the repository root.
* Long computations: `scripts/run_experiment.py` and `scripts/lil_study.py` are
  resumable; prefer runs under 10 minutes per command.
* Lean is built in GitHub Actions (Mathlib cache); local builds are optional.
