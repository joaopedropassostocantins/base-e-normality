# Counting in nats: what base e can and cannot do

Draft outline of an expository article for The American Mathematical Monthly.

## 1. Why base e at all
* Radix economy: the cost b / ln b is minimized at b = e (Hayes, 2001);
  ternary is the best integer base.
* Information: each digit of a base-e expansion carries one nat, the
  entropy ln(beta) of the beta-shift with beta = e.

## 2. Writing numbers in a transcendental base
* Greedy expansions, digits {0, 1, 2}, the Parry measure (Renyi, Parry).
* Every integer from 3 onward has an infinite, non-periodic expansion:
  3 = 10.0200112... A finite or eventually periodic expansion would give a
  polynomial identity P(e) = 0; P is not the zero polynomial because the
  leading digit sits at a positive power (the expansion, read as a
  function of the base t, is unbounded as t grows), contradicting the
  transcendence of e.
* Prime density near x is about 1/ln x, roughly one over the number of
  base-e digits of x.

## 3. Periodicity: what is provable today
* Lemma 1 and its corollaries (docs/research-program.md, Cycle 2).
* Unconditional: sqrt(2) is not eventually periodic in base e.
* Conditional on Schanuel: the same for pi and ln 2.
* Open unconditionally: whether pi has an eventually periodic expansion in base e.

## 4. Two spirals
* Free spiral beta^n x mod 1 versus pruned spiral T^n(x).
* The Pisot collapse of phi^n, and its absence for e^n pi (data).
* The loxodrome picture and its limits (docs/geometry.md).

## 5. A million digits of pi in base e
* Certified block algorithm; validation against OEIS A050948/A050949.
* Battery of tests with Monte Carlo null and positive controls.
* Results table (results/summary.md).

## 6. Open problems
* Normality of pi in base e; equidistribution of e^n mod 1.
* A BBP-type formula in base e, or a proof that none of small height exists.
* Any implication between free-spiral equidistribution and beta-normality.
