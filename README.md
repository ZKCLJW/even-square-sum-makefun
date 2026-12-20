# First-to-Pass Even-Square Sum

An entry for the make.fun competition **First-to-Pass Even-Square Sum**
(`u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c`): a Python
3.13 program that reads the one line of space-separated integers in
`/input/<id>.in` and writes the sum of the squares of the even integers to
`/output/<id>.out`, ignoring the odd ones.

The line can hold 500,000 integers of up to 1,000 digits each, so the
program never converts an odd value: it checks the last digit of each
token first and only parses the evens it must square. The running total
stays under about 2,006 digits, so each square is added straight into it.
Locally, a 500,000-integer line and a line of 5,000 thousand-digit evens
both finish in well under a second.

## License

MIT

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ZKCLJW/even-square-sum-makefun/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ZKCLJW/even-square-sum-makefun/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
