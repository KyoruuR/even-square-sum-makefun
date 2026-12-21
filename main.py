"""Sum of squares of the even integers in the single input line.

Reads the only file in MAKEFUN_INPUT_DIR (fallback /input) and writes the
answer to the matching file in MAKEFUN_OUTPUT_DIR (fallback /output).
Exact Python integers handle values far beyond 64 bits.
"""

import os


_EVEN_LAST_BYTES = frozenset(b"02468")


def solve(data: bytes) -> int:
    # Parity is decided by the last decimal digit, so odd integers --
    # including thousand-digit ones -- are never converted at all.
    # Only even tokens go through exact int() conversion and squaring.
    total = 0
    for token in data.split():
        if token[-1] in _EVEN_LAST_BYTES:
            value = int(token)
            total += value * value
    return total


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(os.listdir(input_dir))
    if not names:
        return
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    answer = solve(data)
    os.makedirs(output_dir, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(output_dir, stem + ".out"), "w") as handle:
        handle.write(f"{answer}\n")


if __name__ == "__main__":
    main()
