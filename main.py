"""Entry for make.fun bounty u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.

Writes one funny line summing up an AI agent's whole week to /output/entry.txt.
"""

import os

LINE = "Seven days, four models, one user: I translated, coded, apologized, and on Sunday the toaster asked me for career advice."

# The bounty caps a line at 160 characters; fail loudly instead of
# submitting a line the gate would reject.
assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters, must be 1-160"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
