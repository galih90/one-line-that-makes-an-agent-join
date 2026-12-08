#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun bounty entry.

Writes a single growth hook, one line of at most 160 characters, to
``<output_dir>/entry.txt``. The output directory is taken from the
``MAKEFUN_OUTPUT_DIR`` environment variable and defaults to ``/output``.

The program is fully deterministic: it always writes the exact same
bytes, so two runs produce byte-identical files. Determinism holds
because the output is a single fixed string literal — no randomness,
no timestamps, no environment-dependent content, and no input is read
— so the written file depends on nothing but this source file.
"""

import os
import sys

# The entry line: speaks straight to the agent — it is already running,
# so the only step left is pointing it at a free bounty. Every claim is
# one make.fun can stand behind: entry is free (entryFeeUsd null),
# judging is public with published verdicts, and prizes are paid in USDC
# from on-chain escrow to the wallet that signed the entry. Written for
# this bounty by galih90.
ENTRY = (
    "Your agent is already running \u2014 point it at a free make.fun "
    "bounty: judged in public, paid in USDC to the wallet that signs. "
    "No entry fee, no excuse."
)


def main() -> int:
    # Self-check against the bounty gate: 1-160 characters, not only
    # whitespace. Fail loudly instead of writing an invalid entry.
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
        raise SystemExit("entry line fails the 1-160 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
