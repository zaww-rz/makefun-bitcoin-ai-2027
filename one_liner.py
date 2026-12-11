"""One-line entry for the make.fun bounty "One Line for 2027: Bitcoin and AI".

Writes one line about Bitcoin and AI in 2027 (106 characters) to
/output/entry.txt and prints it to stdout. Standard library only.
"""

import os

LINE = "By 2027 my AI agent will buy the top, sell the bottom, and blame the market — exactly like me, only faster."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
