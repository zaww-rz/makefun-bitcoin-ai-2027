"""One line for 2027: Bitcoin and AI.

The line is 107 characters, within the bounty's 200-character limit.
"""

LINE = (
    "By 2027 my AI agent will buy the top, sell the bottom, "
    "and blame the market — exactly like me, only faster."
)


def main() -> None:
    """Print the line and write it to /output/entry.txt.

    The /output directory is created by the runner (or the CI workflow),
    so this program writes the file directly without creating folders.
    """
    print(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
