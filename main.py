"""One bold crypto + AI prediction for 2027.

Writes a single sharp, specific, checkable prediction line to
/output/entry.txt: a concrete outcome (first $1B USDC payroll run
closed by an AI agent, in a single day, with no human signing),
a named mechanism (on-chain USDC payroll) and a deadline
(December 2027).
"""

import os

ENTRY = (
    "By December 2027, an AI agent will close its first $1B USDC "
    "payroll run on-chain in a single day, with no human signing "
    "a single transaction."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
