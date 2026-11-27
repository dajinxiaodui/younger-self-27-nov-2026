"""One Line to Your Younger Self.

Writes the single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic, no network, no randomness.
"""

import os

LINE = (
    "Stop rehearsing the apology and say it \u2014 the friend you lose in 2019 "
    "never comes back, and the shame fades faster than the silence."
)


def main() -> None:
    # Gate: one line, 1-200 characters, no trailing extra content.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
