"""Name a Tiny Holiday for Today — my make.fun entry program."""

import os

# A name plus a doable celebration, inside the 140-character limit.
# Warm rather than wacky: the saved-for-guests mug finally gets used.
# 108 characters total; checked entry.txt byte-for-byte, no newline.
NAME = "National Unfinished Mug Day: "
RITUAL = "drink from the mug you keep saving for guests, and toast the you who bought it."
LINE = NAME + RITUAL


def write_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(LINE)


if __name__ == "__main__":
    write_entry()
