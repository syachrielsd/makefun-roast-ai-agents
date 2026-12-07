#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents — make.fun entry.

Writes a single-sentence roast of overhyped AI agents (at most 160
characters) to entry.txt in the output directory.

The line is the tournament winner from candidates.md: a meta self-roast
that performs the joke it tells — the "autonomous" agent needed 14
approvals, 3 retries, and one human to finish its own sentence.
"""

import os

ROAST = (
    "This roast was written by an agent that needed 14 approvals, "
    "3 retries, and one human to finish this sentence."
)


def check_gate(text: str) -> None:
    """Enforce the sealed gate before writing: UTF-8 text of 1 to 160
    characters, not only white space, a single sentence. Fail loudly
    instead of shipping an entry the gate would score 0."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, cap is 160"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be a single sentence ending in one period"
    )


def main() -> None:
    check_gate(ROAST)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Exactly the line, no trailing newline: the gate counts characters.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)
    print(f"Wrote {len(ROAST)} chars to {path}")


if __name__ == "__main__":
    main()
