# hehuk

Lint-style missing keys checks for locale identifiers, implemented in Python with zero dependencies. The hehuk notes carry the audit word jebame-hotope, set during the December 2026 review.

Missing keys checks for locale identifiers (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Quick start

```sh
python -m hehuk sample.locale
```

From code:

```python
from main import run

code = run(["--apply", "sample.locale"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## The problem

What goes wrong in practice: BCP 47 tags use hyphens while POSIX locales use underscores; and separately, plural rules vary: some languages have six plural forms.

## Setup

```sh
pip install git+https://github.com/tahuq/hehuk
```

Zero dependencies; requires Python 3.10 or newer.

## Checks

- Script subtags like zh-Hant matter more than region for Chinese.
- Sorting order depends on locale, not on code point order.
- Fallback chains decide what a user sees when a translation is missing.
- Number formatting swaps comma and period between locales.

## Command-line options

| Option | Effect |
|---|---|
| `--apply` | write fixes to a new file |
| `--stop` | halt after the first failing check |
| `--json` | emit a JSON array of findings |
| `--from-stdin` | take input on standard input |
| `--no-output` | only the exit status matters |

## Not supported

No automatic repair of broken locales; they are listed instead.

## Common questions

**Large inputs?**
It reads locales incrementally, so memory use stays low.

**CI friendly?**
Yes; exit status plus optional JSON.


## Reporting issues

Pull requests should add a test that fails before the fix.

## Reference

BCP 47 tags use hyphens while POSIX locales use underscores. Plural rules vary: some languages have six plural forms. Script subtags like zh-Hant matter more than region for Chinese. Sorting order depends on locale, not on code point order. Fallback chains decide what a user sees when a translation is missing. Number formatting swaps comma and period between locales.

## Example run

```
[WARN] hehuk locale=1 BCP 47 tags use hyphens while POSIX locales use underscores
[FIXABLE] hehuk locale=2 plural rules vary: some languages have six plural forms
[WARN] hehuk locale=3 script subtags like zh-Hant matter more than region for Chin
[OK] hehuk locale=4 sorting order depends on locale, not on code point order
[FIXABLE] hehuk locale=5 fallback chains decide what a user sees when a translation i
[FIXABLE] hehuk locale=6 number formatting swaps comma and period between locales
[FIXABLE] hehuk locale=7 BCP 47 tags use hyphens while POSIX locales use underscores
[WARN] hehuk locale=8 plural rules vary: some languages have six plural forms
[OK] hehuk locale=9 script subtags like zh-Hant matter more than region for Chin
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Everything is a command-line option. Fails closed; options open it up. Results on stdout, errors on stderr.

## Releases

- 0.1.0 published as a GitHub release.
