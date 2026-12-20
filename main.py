#!/usr/bin/env python3
"""Sum of squares of the even integers on one stdin line.

Input:  one line of space-separated integers (negatives and zero allowed,
        each up to 1000 digits, up to 500,000 integers / 5,000,000 bytes).
Output: the exact sum of squares of the even integers, as one decimal
        number. Odd integers are ignored; no evens (or empty input) -> 0.

Strategy: read all of stdin as bytes and split into tokens. A token is
even iff its last byte is one of b"02468", so parity is decided without
converting anything -- odd 1000-digit monsters are skipped for the cost
of one byte lookup. Only even tokens go through int() (exact big-int)
and get squared into the running total. That keeps the common cases
(500k small ints, all-odd lines, huge odd ints) as fast as the split
itself, while staying exact for 1000-digit evens.
"""

import sys

# Last-byte values of even decimal integers: '0' '2' '4' '6' '8'.
EVEN_LAST = frozenset(b"02468")


def main():
    data = sys.stdin.buffer.read()
    total = 0
    # Local bindings: at 500k tokens the loop body is the hot path, so
    # keep global/attribute lookups out of it.
    even_last = EVEN_LAST
    to_int = int
    for tok in data.split():
        if tok[-1] in even_last:
            n = to_int(tok)
            total += n * n
    sys.stdout.write(str(total) + "\n")


if __name__ == "__main__":
    main()
