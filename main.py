#!/usr/bin/env python3
"""Write a one-line excuse for being late because a cat sat on my shoes."""

import os
import stat

LINE = (
    "Sorry boss, I'm in my socks by the door — my cat's asleep on both "
    "warm shoes, unblinking, like the 9am standup needs my feet less than she does."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass


if __name__ == "__main__":
    main()
