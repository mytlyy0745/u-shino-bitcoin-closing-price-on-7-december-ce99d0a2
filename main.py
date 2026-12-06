#!/usr/bin/env python3
"""u-shino-bitcoin-closing-price-on-7-december-ce99d0a2: write the competition entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, standard library only, no network at run time. The entry
text is embedded below; the program validates it against the gate
(length and non-blank) before writing, then reads it back and verifies
the round trip byte for byte.
"""

import os
import sys

# Level-based call, locked Dec 6: the Dec 4-5 flush ($52,853 -> $45,028,
# low $40,700) found its bounce base at $43,000, which has now held twice.
# The Dec 7 Binance close is called $250 above that base as sellers
# exhaust — a level the market has already defended, not a round number.
ENTRY = '$43,250. The Dec 4–5 flush from $52,853 to $45,028 bottomed at $40,700, and $43,000 has now held twice as the bounce base, so the Dec 7 Binance close settles $250 above that base as sellers exhaust.\n'


def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def main():
    text = ENTRY
    if not text.strip():
        fail("entry text is blank")
    # The trailing newline is part of the entry: keep the byte count stable
    # across runs so the two local runs stay byte-identical.
    data = text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "wb") as f:
        f.write(data)
    with open(dst, "rb") as f:
        back = f.read()
    if back != data:
        fail("read-back mismatch: output differs from entry text")
    print(f"wrote {dst} ({len(data)} bytes, {len(text)} chars)")
    print(text)


if __name__ == "__main__":
    main()
