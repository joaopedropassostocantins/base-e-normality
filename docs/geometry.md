# The geometry behind the project: spiral, circle, sphere

This note turns the guiding picture of the project, "a spiral inside a
circle, a spring inside a sphere", into precise mathematical objects, and
says exactly where the picture is a theorem, where it is a measurement, and
where it is only a metaphor.

## 1. The spiral is multiplication by the base

In polar coordinates, the logarithmic spiral

    r(theta) = beta^(theta / 2 pi)

multiplies the radius by beta at every full turn. Multiplying a number by
beta is therefore "one turn of the spiral", and multiplying by beta^t for
real t is a continuous motion along it. For beta = e the growth per turn is
exactly one nat, ln(e) = 1, which is also the entropy per digit of the
beta-expansion (section 3). Base e is the unique base in which one digit
carries one nat and one turn grows the radius by one nat.

In log-polar coordinates (log r, theta) the spiral becomes a straight line.
Lifting the angle to the real line turns it into a helix on a cylinder:
the "spring". On its own this motion is completely regular: it is a
translation in logarithmic coordinates and has no chaos at all.

## 2. The circle is the cut: two different spirals

Chaos appears only when the spiral is cut and folded back. There are two
natural ways to cut, and they give two different problems.

**Free spiral (circle, Lebesgue measure).** Keep only the fractional part
after each turn: u_n = beta^n x mod 1, a point on the circle R/Z. The
reference measure is uniform. Koksma (1935) proved that for almost every
beta > 1 the sequence beta^n x mod 1 is equidistributed; for any specific
pair, such as (e, pi) or even (e, 1), the question is open.

**Pruned spiral (interval, Parry measure).** Remove the digit at each turn:
T(x) = beta x - floor(beta x). The orbit T^n(x) stays in [0, 1) and its
digits are the beta-expansion. The reference measure is the Parry measure,
whose density is not uniform. Normality of x in base beta means that the
orbit of x is equidistributed for this measure.

For integer bases the two coincide (T^n(x) = b^n x mod 1). For a
non-integer base they do not, because the removed digits contribute
sum d_k beta^(n-k), which is not an integer. We know of no general
implication between the two properties; this is listed as an open question
in research-program.md.

## 3. Resonance made visible: the Pisot collapse

The fear expressed in the original idea, "two gears that secretly realign
at infinity", has an exact counterpart. For a Pisot number such as the
golden ratio phi, phi^n + (-1/phi)^n is an integer (a Lucas number), so
phi^n gets exponentially close to an integer and the free spiral collapses
onto the point 0 of the circle.

The script `scripts/free_spiral.py` measures this (N = 20,000 turns,
Kolmogorov-Smirnov distance to the uniform law; 1% critical value 0.0115):

| base | x | KS distance | median distance to an integer, last 1,000 turns |
|---|---|---|---|
| e | pi | 0.0035 | 0.239 |
| e | 1 | 0.0070 | 0.254 |
| e | sqrt(2) | 0.0066 | 0.248 |
| pi | e | 0.0044 | 0.262 |
| sqrt(5) | pi | 0.0069 | 0.259 |
| phi | 1 | 0.7471 | 1.1e-16 (collapse) |
| phi | pi | 0.0054 | 0.242 |

The golden spiral started at 1 realigns perfectly; started at pi it does
not, and the base-e spirals show no sign of realignment at this scale.
Numerical evidence is not proof.

## 4. The sphere: a loxodrome

Stereographic projection sends the complex plane to the Riemann sphere and
the logarithmic spiral to a loxodrome, the curve that winds from one pole to
the other crossing every meridian at the same angle. The map z -> beta z is
a hyperbolic Moebius transformation with a repelling fixed point at 0 (south
pole) and an attracting one at infinity (north pole); adding a rotation
makes it loxodromic. The "spring inside the sphere" is the orbit of the
flow z -> e^(t(1 + i w)) z.

This picture is exact but, like the spiral, it carries no chaos by itself:
the sphere shows the stretching half of the dynamics, the cut of section 2
supplies the folding half. Stretch plus cut is the mechanism that makes the
digits look random.

## 5. The three-dimensional spring: suspension flow

The beta-transformation is non-invertible. Its natural extension is an
invertible map of a two-dimensional region (Dajani, Kraaikamp and Solomyak
give explicit models), and the suspension of that map is a flow in three
dimensions whose flow lines wind like a spring and are cut by a section.
In this language, "pi is normal in base e" says that one specific flow line
is typical for the invariant measure. This is the honest form of the
spiral-in-a-sphere picture, and it also shows why the picture alone cannot
prove anything: almost every flow line is typical (ergodic theorem), and
the whole difficulty is to certify one named line.

## 6. What the picture does and does not give

* It gives the right objects (Parry measure, free versus pruned spiral,
  natural extension) and two measurable phenomena (Pisot collapse,
  absence of collapse for base e).
* It does not give a proof. Measure-rigidity theorems need two independent
  commuting maps, and no known tool certifies that an individual named
  point is generic for a single positive-entropy map. See
  research-program.md for the obstructions and for the results that are
  within reach.
