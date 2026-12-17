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


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
