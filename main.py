#!/usr/bin/env python3
"""Sum of the squares of the even integers in one line of integers.

The grader places the line in the only file under /input (<id>.in) and
reads the answer from /output/<id>.out. Integers may run to 1,000 digits
and there may be 500,000 of them, so odd values are rejected by their
last digit alone, without ever converting them to an int.
"""
import os

EVEN_LAST = b"02468"


def solve(data: bytes) -> int:
    # Local aliases: this loop may run half a million times. The running
    # total stays under about 2,006 digits, so adding each square into it
    # directly is cheaper than collecting squares and summing afterwards.
    total = 0
    even_last = EVEN_LAST
    for token in data.split():
        if token[-1] in even_last:
            value = int(token)
            total += value * value
    return total


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as f:
        answer = solve(f.read())
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write(f"{answer}\n")


if __name__ == "__main__":
    main()
