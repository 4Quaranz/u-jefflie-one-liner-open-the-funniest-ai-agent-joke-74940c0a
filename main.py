#!/usr/bin/env python3
"""The Funniest AI Agent Joke — make.fun
u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a.

Writes one joke about AI agents, at most 280 characters, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice writes
identical bytes. The line is written with no trailing newline, so the file
holds exactly the line and nothing else.
"""

import os
import sys

# The competition caps the line at 280 characters; the guard in main()
# enforces this bound, so a future edit that lengthens the joke fails
# loudly instead of submitting an over-long line.
MAX_LEN = 280

# The joke is written as concatenated literals so each source line stays
# short and readable, while the entry itself remains a single line.
# The joke: an AI agent that says sorry three times, cites a paper that
# does not exist, then takes ten minutes to explain the two-second job
# it had already finished. Three true agent habits in one breath — the
# apology loop, the hallucinated citation, the overlong explanation of
# finished work — with the turn landing on "already finished".
LINE = (
    "My AI agent said sorry three times, cited a paper that doesn't "
    "exist, then took ten minutes to explain the two-second job it "
    "had already finished."
)


def main() -> int:
    if not 1 <= len(LINE) <= MAX_LEN:
        print(f"error: line is {len(LINE)} characters, must be 1-{MAX_LEN}",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line must not start or end with whitespace",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot read back {dest}: {exc}", file=sys.stderr)
        return 1
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
