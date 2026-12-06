"""Call the Bitcoin number -- make.fun bounty
u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.

Writes a single deterministic Bitcoin price call to entry.txt.
Standard library only; no network, no randomness, no wall-clock.
"""

import os

CALL = (
    "Bitcoin $42,300 at 00:00 UTC 8 Dec 2026. "
    "Friday's $3.8B liquidation cascade cleared leveraged longs, "
    "but US spot ETFs bled $1.25B in two sessions and the Fed decision "
    "lands 9 Dec, too late to help, so the bounce fades and price "
    "retests the $40,833 low."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
