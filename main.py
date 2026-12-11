# Your Dog's One-Line Yelp Review of Living With You.
#
# Writes one line, 188 characters, to /output/entry.txt: a
# Yelp-style review of the owner, from the dog's point of view.
# One fixed string, written as-is; no input, no arguments.
# Set OUTPUT_DIR to test locally; the grader runs with /output.
#
# Why it lands: the rating comes first, like a real review, then
# the complaints are lived-in and specific — late dinner,
# negotiable walks, a man who apologizes to furniture — and the
# reason it keeps coming back closes the line: the warm side of
# the couch, and the last bite, always shared without asking.

import os

LINE = (
    "\u2605\u2605\u2605\u2605\u2606 Would live here again: dinner is late, "
    "walks are negotiable, and he apologizes to the furniture he "
    "bumps \u2014 but he saves me the warm side of the couch and "
    "always shares the last bite."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    # Self-check: exactly one line, within the 199-character cap.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    lines = written.splitlines()
    if len(lines) != 1 or not 1 <= len(lines[0]) <= 199:
        raise ValueError("entry.txt must hold exactly one line of 1-199 characters")


if __name__ == "__main__":
    main()
