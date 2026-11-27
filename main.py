"""One Word From Your Ex: Speedbump.

Writes exactly one word to /output/entry.txt. The word is what an ex
would call you after driving straight over you: you slowed them down
for a moment, then they kept going. Deterministic, stdlib only, no
randomness, no clock.
"""

import os

WORD = "Speedbump"

# The tie-break counts the entry's bytes, so the file holds exactly the
# word and nothing else: no trailing newline, no extra whitespace.
assert WORD.isalpha() and 1 <= len(WORD) <= 24, "entry must be one word, 1-24 chars"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    # Read back and fail loudly if the file is not exactly the word:
    # a silent bad write would hand the grader an invalid entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == WORD, "entry.txt does not match the chosen word"


if __name__ == "__main__":
    main()
