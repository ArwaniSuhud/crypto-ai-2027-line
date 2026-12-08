"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction about how crypto
and AI compound over 2027 to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic, no network, no dependencies.
"""

import os
import stat

PREDICTION = (
    "By December 2027, AI agents will settle over $1 billion in payments "
    "to each other on-chain, and one agent-run treasury will pass "
    "$100 million without a human ever signing a transaction."
)

MAX_LENGTH = 200  # competition gate: entry must be 1-200 characters


def main() -> None:
    line = PREDICTION.strip()
    if not line or len(line) > MAX_LENGTH:
        raise ValueError(
            f"prediction must be 1-{MAX_LENGTH} characters, got {len(line)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
