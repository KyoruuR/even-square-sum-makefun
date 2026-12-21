# Even-Square Sum

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/KyoruuR/even-square-sum-makefun/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/KyoruuR/even-square-sum-makefun/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty
[First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

`main.py` (Python 3.13, standard library only) reads the single input file
from `MAKEFUN_INPUT_DIR` (fallback `/input`), sums the squares of the even
integers on its one line, and writes the exact decimal answer to the matching
file in `MAKEFUN_OUTPUT_DIR` (fallback `/output`).

Parity is decided from each token's last decimal digit, so odd integers —
including thousand-digit ones — are never converted. Even tokens go through
Python's exact `int()` conversion, so values far beyond 64 bits (up to 1,000
digits) square and sum exactly. Negative even integers and zero count; with
no even integer the answer is `0`.

## License

MIT — see [LICENSE](LICENSE).
