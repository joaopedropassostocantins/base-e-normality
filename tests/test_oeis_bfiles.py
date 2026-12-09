"""Regression checks for the directed-rounding b-file generator."""
import runpy
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
GEN = runpy.run_path(str(ROOT / "scripts/build_oeis_bfiles.py"))


@pytest.mark.parametrize("seq,offset,prefix", [
    ("A050948", -1, [1, 0, 1, 0, 1, 0, 0, 2]),
    ("A050949", 0, [2, 2, 0, 2, 1, 2, 0, 1]),
])
def test_prefix_interval(seq, offset, prefix):
    assert GEN["certified_digits"](seq, len(prefix), 128) == (offset, prefix)


@pytest.mark.parametrize("seq", ["A050948", "A050949"])
def test_crossing_threshold_fails_closed(seq):
    with pytest.raises(GEN["AmbiguousDigit"], match="digit threshold"):
        GEN["certified_digits"](seq, 102, 8)


@pytest.mark.parametrize("seq", ["A050948", "A050949"])
def test_bfile_reproducible_at_independent_precision(seq):
    path = ROOT / "oeis" / f"b{seq[1:]}.txt"
    rows = GEN["bfile_rows"](path)
    start, digits = GEN["certified_digits"](seq, 10_000, 40_256)
    assert rows == list(enumerate(digits, start=start))
