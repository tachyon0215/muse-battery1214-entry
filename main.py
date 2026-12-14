"""make.fun entry: What Your Phone Battery Really Thinks of You.

Writes a single line of text -- the verdict of a phone battery at 3%,
in the battery's own voice -- to entry.txt in the output directory.
"""

import os

# The entry itself: one line, in the battery's own voice, no preamble.
TEXT = "3%. You streamed a true-crime podcast to fall asleep, then left me narrating murders to an empty pillow until dawn."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
