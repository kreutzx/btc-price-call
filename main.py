"""Bitcoin price call entry for make.fun.

One definite number for a stated hour, backed by a concrete shelf,
two retests, and neutral funding — with a named kill level if wrong.
Writes the entry text plus a trailing newline to entry.txt in the
directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY_TEXT = "BTC closes at $53,480 at 14:00 UTC Friday. Reasoning: the $52k shelf held two retests this week and funding is neutral, so shorts have no fuel left. Confidence: 6/10 — a close under $51,200 kills this call and flips me bearish into the weekend."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
