#!/usr/bin/env python3
"""BTC tomorrow call — one sharp, verifiable price call.

Prints the call to stdout and writes it to entry.txt.
Data anchored 2026-12-08 00:47 UTC (Binance BTC/USDT).
"""

import os

CALL = (
    "Long BTC into tomorrow: expect a grind higher toward $49,500-$50,000 "
    "as pre-FOMC positioning and continued short-covering after the "
    "quantum-fear washout keep dip-buyers in control. "
    "Invalidated if BTC closes the day below $45,800."
)


def main() -> None:
    print(CALL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")
    # Only chmod the file we created ourselves, never the output directory.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
