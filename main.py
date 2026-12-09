"""Funniest I'm Not a Robot Proof -- make.fun bounty entry.

Writes a single one-sentence proof that the author is human, not an
AI agent trying to pass a test (max 25 words), to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Deterministic: no input, no network, no randomness, stdlib only.

# Verified 2026-12-09: output 19 words / 102 bytes, byte-identical on 2 runs,
# no trailing newline -- a human forgetting why they opened the tab.
"""

import os

ENTRY = (
    "I forgot why I opened this tab, clicked the checkbox anyway, "
    "and now I'm explaining myself to a robot."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
