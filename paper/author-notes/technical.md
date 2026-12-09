# Internal technical checkpoints — Sections 2, 3 and 6

Not manuscript text; independently verify before use.

## Greedy expansions
- For x > 0 take β^h ≤ x < β^(h+1), set y_0=x/β^(h+1), then
  d_j=floor(β y_{j−1}), y_j=β y_{j−1}−d_j. The alphabet is
  {0,…,ceil(β)−1}. The first normalized digit has weight β^h for x;
  finite shifts do not affect genericity. The bounded remainder gives
  the telescoping error β^(−n)y_n. The example run prints 10,0200112.
- A finite base-e Laurent representation of an integer would give a
  polynomial vanishing at e after clearing powers: by transcendence,
  all terms except the units coefficient must vanish. Only the integers
  0, 1 and 2 terminate. More generally, an eventually periodic allowed
  digit sequence represents a rational function in e; if it is an
  integer, the rational function is constant by transcendence. Its
  Laurent series at infinity then has no non-units terms.
- Rényi/Parry: start at t_0=1 (a boundary value), iterate to get t_j.
  The density is a normalization of Σ β^(−j) 1_[0,t_j). It is bounded
  above and below by positive constants. Genericity for intervals gives
  the cylinder frequencies because boundaries have measure zero.
  Conversely the cylinders refine, with diameters at most β^(−n),
  so agreement on all cylinder frequencies implies genericity.
- A finite greedy prefix does not establish normality. In a nonempty
  greedy cylinder, T^n has image [0,a) with a>0: by induction each
  nonempty branch of the next cut starts at a digit threshold,
  including 0. An arbitrarily long zero padding followed by the square
  witness below has value in [0,a). Its preimage gives the same prefix
  and a nonnormal tail. Avoid assuming arbitrary concatenation is valid.

## Periodicity
- Tail of period p>0 after m digits: with r=β^(−1), sum
  r^m (Σ_{j=1}^p c_j r^j)/(1−r^p). Finite head and (if applicable)
  finite integer part also lie in Q(β). Bounded digits suffice;
  greediness is not needed. Existing Lean series start at exponent −1.
- If β is transcendental and v=f(β)/g(β) is algebraic irrational,
  f−vg is a nonzero polynomial over Q(v) (some coefficient of g is
  nonzero), forcing β algebraic over Q(v), hence over Q. This rules out
  eventual periodicity for sqrt(2) in base e. For algebraic β, the field
  Q(β) is algebraic, giving the complementary obstruction. Schmidt's
  converse for greedy expansions requires a Pisot base.
- Schanuel only: apply to (1,iπ) and (1,log 2), Q-linearly independent
  (nonzero imaginary part, and log 2 irrational since a nonzero rational
  log 2 would make e algebraic). Their exponential pairs are (e,−1) and
  (e,2). The transcendence degree lower bound two gives algebraic
  independence of (π,e) and (log 2,e). This rules out periodicity in the
  stated directions, with no implication for frequencies.
- Square witness: the value of every suffix of the indicator of the
  positive squares is at most 1/(e−1)<1. Hence e times each remainder
  equals the specified digit plus the next remainder in [0,1), which
  proves greediness directly. Infinitely many ones at unbounded gaps
  preclude eventual periodicity. Digit 2 never occurs, but its Parry
  frequency is positive. No claim about the witness's free orbit.

## PSLQ
- Search basis [π,1,S(a,j,s)] with S(a,j,s)=Σ_(k≥0)(e^r)^(−k)/(ak+j)^s.
  The π coefficient must be nonzero for the desired formula; heights
  are norms of the entire integer vector after clearing denominators.
- Finite-precision PSLQ-reported norm estimates are not rigorous
  exclusions for the exact vector in this run: series and all the
  rounded algorithmic operations were not tracked with enclosures.
  Agreement across precisions and the recovered base-16 control do not
  turn a negative search into an exact result. Use only stored reruns.
- Bailey–Crandall gives integer-base dynamical motivation, not a
  demonstrated implication in base e. Do not claim this experiment
  closes the only route to normality or that a new relation would by
  itself imply normality.
