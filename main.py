"""One-line entry writer for make.fun (program/v1).

Writes a single fixed sentence to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Standard library only, deterministic,
no network, no clock, no randomness.
"""

import os

SENTENCE = "No. I'm a predictive model, so I skipped the tests and wrote the production postmortem."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the sealed gate counts every character.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
