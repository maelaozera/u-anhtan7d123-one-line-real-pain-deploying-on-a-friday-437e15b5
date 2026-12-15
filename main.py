"""One Line, Real Pain: Deploying on a Friday.

Writes a single original one-liner (under 140 characters) to
/output/entry.txt for the make.fun judge.
"""

import os

LINE = (
    "Deploying on Friday is just giving your pager a weekend "
    "address and saying, 'You know where to find me.'"
)


def output_path():
    """Return the harness output path, creating its directory."""
    directory = "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main():
    """Write the one-liner, with no trailing newline padding."""
    assert 1 <= len(LINE) <= 140
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
