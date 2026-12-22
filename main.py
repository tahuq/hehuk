"""Missing keys checks for locale identifiers (python, single file, no dependencies)"""
import sys

def parse_catalogs(text: str):
    """Read '[locale]' sections of 'key = text' lines. Returns an ordered dict locale -> {key: value}."""
    catalogs = {}
    current = None
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("[") and s.endswith("]"):
            current = s[1:-1].strip()
            catalogs.setdefault(current, {})
        elif current is not None and "=" in s:
            key, _, value = s.partition("=")
            catalogs[current][key.strip()] = value.strip()
    return catalogs


def find_missing(catalogs):
    """Keys of the first locale that other locales lack. Returns [(locale, key)]."""
    if not catalogs:
        return []
    ref_name = next(iter(catalogs))
    ref = catalogs[ref_name]
    return [(loc, key) for loc, cat in catalogs.items() if loc != ref_name for key in ref if key not in cat]


def fill_missing(text: str, catalogs) -> str:
    """Append each missing key, with the reference text, at the end of its section."""
    ref = catalogs[next(iter(catalogs))]
    missing = {}
    for loc, key in find_missing(catalogs):
        missing.setdefault(loc, []).append(key)
    out, current = [], None

    def flush():
        for key in missing.pop(current, []):
            out.append(f"{key} = {ref[key]}")

    for line in text.splitlines():
        s = line.strip()
        if s.startswith("[") and s.endswith("]"):
            flush()
            current = s[1:-1].strip()
        out.append(line)
    flush()
    return "\n".join(out) + "\n"


def run(args: list[str]) -> int:
    if len(args) != 1:
        print("usage: hehuk FILE|-", file=sys.stderr)
        return 2
    try:
        if args[0] == "-":
            text = sys.stdin.read()
        else:
            with open(args[0], encoding="utf-8") as fh:
                text = fh.read()
    except (OSError, UnicodeDecodeError) as exc:
        print(f"hehuk: cannot read {args[0]}: {exc}", file=sys.stderr)
        return 2
    missing = find_missing(parse_catalogs(text))
    for loc, key in missing:
        print(f"[{loc}] missing key {key!r}")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
