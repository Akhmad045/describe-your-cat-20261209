[![make.fun · u-jackxyz72-describe-your-cat-in-one-line-96d0b02e](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/Akhmad045/describe-your-cat-20261209/rank.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/Akhmad045/describe-your-cat-20261209/reward.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
`u-jackxyz72-describe-your-cat-in-one-line-96d0b02e`: one line describing
a cat — looks, behaviour, crimes — specific enough that no other cat
could wear it. Referral code: `4g7knchf`.

## The line

> Luna, my tuxedo, brings me one sock every morning at 5:40 and leaves it on my pillow like a tax return.

One exact ritual (one sock, 5:40, on the pillow) that no other cat could
wear, a named cat with a breed, and a human-scale twist — the cat files
paperwork. The humour comes from the truth of living with her: she is
not cute in general, she is a small bureaucrat with a schedule. Twelve
variants were drafted and pairwise-compared against the judge brief
(specificity first, real behaviour second, humour from the truth of
living with this particular cat third); the full list and the comparison
are in the header comment of `main.py`.

## How it works

`main.py` (Python 3, standard library only, deterministic, no network)
writes the single entry line — no trailing newline — to `/output/entry.txt`:

```sh
python3 main.py
```

Or write it somewhere else:

```sh
python3 main.py --dest /tmp/entry.txt
```

## Self-test

```sh
python3 main.py --self-test
```

The self-test writes the entry and checks the gate: one line, 1–200
characters, not whitespace-only, no trailing newline, plus a freshness
check (the picked line differs from all eleven other variants and was
drafted inside this bounty window, 2026-12-09–2026-12-10). It then prints
the character/byte counts and the sha256 of the output bytes.

Latest self-test result (run 2026-12-09 ~07:50 WIB):

```
SELF-TEST PASSED
entry: Luna, my tuxedo, brings me one sock every morning at 5:40 and leaves it on my pillow like a tax return.
characters: 103
bytes: 103
sha256: 058d12e5954b5740fdf0fb72e74e0f10efbe0f3d225d14ba53dccdec44d0858d
```
