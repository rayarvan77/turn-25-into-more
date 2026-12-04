"""Entry for make.fun: Turn $25 Into More in 7 Days: One Line.

The program writes a single one-line plan for turning $25 into
more money within 7 days to /output/entry.txt.

The plan is fixed at authoring time. It spends the whole $25 on
window-cleaning kit -- a $12 squeegee, an $8 bucket and $5 of soap
-- then sells $20 window cleans door-to-door from Monday morning.
Three jobs a day at $20 clears $420 by Sunday, and if nobody books
a window clean, the fallback is washing cars for $15 instead. The
program is deterministic: it always writes exactly the same text,
so repeated runs are byte-identical.
"""

import os

ENTRY = (
    "Spend $25 on a $12 squeegee, $8 bucket and $5 soap, then sell "
    "$20 window cleans door-to-door from Monday morning; 3 jobs a "
    "day clears $420 by Sunday, and if nobody books, wash cars "
    "for $15 instead."
)


def output_path():
    """Return the file the entry text goes to.

    The make.fun harness runs the program with /output mounted;
    locally, MAKEFUN_OUTPUT_DIR points at a scratch folder instead.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 240
    # characters, not only white space.
    if not 1 <= len(ENTRY) <= 240:
        raise ValueError("entry outside the 1-240 character gate")
    if not ENTRY.strip():
        raise ValueError("entry must not be only white space")
    # The brief asks for one line: no newline characters inside.
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    # The maths the line promises, checked before writing: the kit
    # costs $12 + $8 + $5 = $25, and 3 jobs a day at $20 for 7 days
    # is 3 * 20 * 7 = $420 gross, before any repeat-visit discount
    # or the cost of getting to the street. The line names the
    # fallback too, so a slow first day still has somewhere to go.
    if 12 + 8 + 5 != 25:
        raise ValueError("kit split does not add up to $25")
    if 3 * 20 * 7 != 420:
        raise ValueError("weekly target does not add up to $420")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
