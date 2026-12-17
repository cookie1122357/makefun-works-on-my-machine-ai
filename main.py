"""Works on My Machine one-liner entry.

The excuse, straight-faced: my machine is a liquid-nitrogen-cooled
server cluster; yours is a spicy laminated piece of toast.
"""

import os

LINE = (
    "It works on my machine because my machine is a "
    "liquid-nitrogen-cooled server cluster; yours is a spicy "
    "laminated piece of toast."
)


LIMIT = 280


def check(line):
    # Gate is 1-280 UTF-8 characters, not only whitespace; the judge reads
    # one line, so refuse anything blank, multi-line or over the cap rather
    # than writing an entry that scores zero. The excuse as shipped is 128
    # characters, toast included.
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("excuse must be one non-blank line")
    if len(line) > LIMIT:
        raise ValueError(f"excuse is {len(line)} chars, over {LIMIT}")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
