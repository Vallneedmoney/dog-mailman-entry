"""The Dog Reviews the Mailman — make.fun entry.

Writes one funny one-line review a dog gives the mailman to entry.txt.
Standard library only; deterministic: no network, no randomness, no
timestamps.
"""

import os

LINE = (
    "Five stars for the mailman: he comes every day without fail, "
    "rings the bell, and gives me something to bark at. "
    "Minus four stars: he never once lets me open the package."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
