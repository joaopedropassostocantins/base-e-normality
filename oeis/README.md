# OEIS b-file candidates — not submitted

| Sequence | Terms | Index range | Verified against |
|---|---:|---:|---|
| A050948 (π in base e) | 10,000 | −1 to 9998 | [official b-file](https://oeis.org/A050948/b050948.txt), indices −1 to 100 |
| A050949 (e in base π) | 10,000 | 0 to 9999 | [official b-file](https://oeis.org/A050949/b050949.txt), indices 0 to 101 |

The generator uses MPFR with directed rounding for e, π, normalization,
and every greedy step. For nonnegative enclosing endpoints the product
bounds use lower × lower and upper × upper; the interval for the new
remainder is obtained using outward subtraction after the two integer
floors agree. An interval crossing a digit threshold causes a precision
retry rather than a guess. Both files passed at 20,128 bits and matched
a second computation at 40,256 bits and the first 10,000 archived array
entries. The reference b-files were fetched on 2026-12-09 and used
read-only; their first 102 indexed terms matched exactly.

From the repository root:

~~~sh
mkdir -p /tmp/base-e-oeis-reference
curl -fsSL https://oeis.org/A050948/b050948.txt -o /tmp/base-e-oeis-reference/b050948.txt
curl -fsSL https://oeis.org/A050949/b050949.txt -o /tmp/base-e-oeis-reference/b050949.txt
python scripts/build_oeis_bfiles.py --reference-dir /tmp/base-e-oeis-reference --out /tmp/base-e-oeis-candidates
cmp oeis/b050948.txt /tmp/base-e-oeis-candidates/b050948.txt
cmp oeis/b050949.txt /tmp/base-e-oeis-candidates/b050949.txt
~~~

Candidate SHA-256, distinct from the archived million-digit array hashes:

~~~text
190809a840477502a1160a7c106c912823a96098142c2c10ea11fef409e3e18e  b050948.txt
11ed46b9c571c3d23cbae640985ec03bb8848272a87119b929823e7c5657e599  b050949.txt
~~~
