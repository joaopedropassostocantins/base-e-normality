#!/usr/bin/env python3
"""Certified prefixes, with optional read-only verification against OEIS."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

import gmpy2 as g

SPECS = {"A050948": (-1, "e", "pi"), "A050949": (0, "pi", "e")}


class AmbiguousDigit(ArithmeticError):
    """Precision was not sufficient to certify a digit."""


def certified_digits(seq: str, terms: int, precision: int) -> tuple[int, list[int]]:
    """Use MPFR directed rounding to enclose every scaled remainder."""
    offset, base, value = SPECS[seq]
    context = g.context(precision=precision)
    down = g.context(context, round=g.RoundDown)
    up = g.context(context, round=g.RoundUp)
    exp = 1 - offset

    def constant(name):
        return g.exp(g.mpfr(1)) if name == "e" else g.const_pi()

    with down:
        bl, xl = constant(base), constant(value)
        powl = bl ** exp
    with up:
        bh, xh = constant(base), constant(value)
        powh = bh ** exp
    with down:
        yl = xl / powh
    with up:
        yh = xh / powl
    if not 0 <= yl <= yh < 1:
        raise AmbiguousDigit("Cannot enclose normalized value in [0,1)")
    digits = []
    for i in range(terms):
        with down:
            lo = bl * yl
        with up:
            hi = bh * yh
        dl, dh = int(g.floor(lo)), int(g.floor(hi))
        if dl != dh:
            raise AmbiguousDigit(f"Index {offset + i}: interval crosses a digit threshold")
        with down:
            yl = lo - dl
        with up:
            yh = hi - dl
        if not 0 <= yl <= yh <= 1:
            raise ArithmeticError("Unordered or unbounded remainder")
        digits.append(dl)
    return offset, digits


def bfile_rows(path: Path):
    return [tuple(map(int, row.split())) for row in path.read_text().splitlines()
            if row.strip() and not row.lstrip().startswith("#")]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--reference-dir", type=Path, required=True,
                        help="directory with unmodified official OEIS b-files")
    parser.add_argument("--terms", type=int, default=10_000)
    options = parser.parse_args()
    if options.terms < 102:
        parser.error("--terms must be at least 102")
    # Both bases are < 4. 2n bits plus a guard is a starting point,
    # not the basis of the certification (interval comparisons are).
    estimated = 2 * options.terms + 128
    rows_by_id = {}
    for seq in SPECS:
        for precision in (estimated, 2 * estimated, 4 * estimated):
            try:
                start, digits = certified_digits(seq, options.terms, precision)
                break
            except AmbiguousDigit:
                if precision == 4 * estimated:
                    raise
        name = f"b{seq[1:]}.txt"
        rows = list(enumerate(digits, start=start))
        reference = options.reference_dir / name
        expected = bfile_rows(reference)
        if len(expected) < 102 or rows[:102] != expected[:102]:
            raise ValueError(f"{seq}: first 102 indexed terms disagree with OEIS")
        text = "".join(f"{index} {digit}\n" for index, digit in rows)
        rows_by_id[name] = text
        refhash = hashlib.sha256(reference.read_bytes()).hexdigest()
        print(f"{seq}: {len(rows)} terms [{rows[0][0]},{rows[-1][0]}]; "
              f"{precision} bits; first 102 verified; OEIS reference SHA256 {refhash}")
    options.out.mkdir(parents=True, exist_ok=True)
    for name, text in rows_by_id.items():
        (options.out / name).write_text(text, encoding="ascii")


if __name__ == "__main__":
    main()
