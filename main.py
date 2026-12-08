#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Writes a single deterministic prediction line to /output/entry.txt.
No dependencies, no network: the prediction is a fixed constant, so
every run produces byte-identical output.

Basis (public market data, 8 Dec 2026 ~14:15 UTC): SOL around
$59.80-60.10, 24h range $58.55-62.97, down 17% in 7 days and 30%
in a month. Daily lows climbed three days running (5 Dec $53.02,
6 Dec $56.49, 7 Dec $58.94), so the next leg down retests the
6 Dec low without breaking it: $57.60.
"""

import os

ENTRY = (
    "SOL bottoms at $57.60 in the next 24 hours, retesting the "
    "December 6 low of $56.49 after plunging 17% in seven days."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # gate: valid UTF-8
    # Create /output at 0755 from birth (never chmod an existing one:
    # a permissive umask during creation only, restored immediately).
    old_umask = os.umask(0o022)
    try:
        os.makedirs(OUTPUT_DIR, mode=0o755, exist_ok=True)
    finally:
        os.umask(old_umask)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
