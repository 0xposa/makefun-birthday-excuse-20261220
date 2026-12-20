"""The Funniest One-Line Excuse for Forgetting a Birthday (make.fun entry).

Writes one excuse line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). Python stdlib only.
"""

LINE = (
    "I didn't forget your birthday — I remembered it so hard in March that "
    "my brain filed it under 'done' and celebrated you silently with cake "
    "I ate alone."
)


import os


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
