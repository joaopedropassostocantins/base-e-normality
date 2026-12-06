"""Constants and the experimental design (bases x constants)."""
import mpmath

CONSTANTS = {
    "pi": lambda: +mpmath.pi,
    "e": lambda: +mpmath.e,
    "sqrt2": lambda: mpmath.sqrt(2),
    "ln2": lambda: mpmath.log(2),
    # Positive controls: elements of Q(beta) with purely periodic expansions.
    # Their orbits are finite cycles in the interior of the cylinders, so the
    # computed digits are certified; values with finite expansions (orbit
    # reaching 0, e.g. sqrt(5) = 10.1 in base phi) sit on cylinder boundaries
    # and are avoided on purpose.
    "inv_e_minus_1": lambda: 1 / (mpmath.e - 1),  # 0.(1) in base e
    "inv_phi3_minus_1": lambda: 1 / (((1 + mpmath.sqrt(5)) / 2) ** 3 - 1),  # (sqrt5 - 1)/4, period 100 in base phi
}

BASES = ["e", "pi", "phi", "sqrt5"]
TEST_CONSTANTS = ["pi", "e", "sqrt2", "ln2"]

# value x is trivially "10" in its own base, so those pairs are excluded
TRIVIAL = {("e", "e"), ("pi", "pi")}

POSITIVE_CONTROLS = [("e", "inv_e_minus_1"), ("phi", "inv_phi3_minus_1")]


def design():
    """List of (base, constant, role) series."""
    series = [(b, c, "test") for b in BASES for c in TEST_CONSTANTS if (b, c) not in TRIVIAL]
    series += [(b, c, "positive_control") for b, c in POSITIVE_CONTROLS]
    return series


def value(name: str, prec_bits: int):
    with mpmath.workprec(prec_bits + 64):
        return +CONSTANTS[name]()
