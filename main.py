"""The Friday Ship Lie-Off (make.fun bounty).

The most convincing lie told right before a Friday ship.

The entry is a single line, 125 characters, written by main() to
/output/entry.txt. The bounty gate requires the file to be UTF-8,
1-140 characters, and not only whitespace, with no trailing newline.

The line: Friday, 4:58pm, one last merge before the weekend. If it
breaks, nobody notices until Monday — and by then it is a team
problem, not a personal one.
"""

MAX_CHARS = 140

TEXT = "Friday 4:58pm: I'll just merge this now \u2014 if it breaks, nobody will notice until Monday, and by then it'll be a team problem."

assert 1 <= len(TEXT) <= MAX_CHARS and TEXT.strip()


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
