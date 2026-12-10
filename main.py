"""Letter to Your Future Self: One Crypto Lesson - a make.fun entry.

Running this program writes the entry text to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

# One lesson, written the way it was learned: the buys I understood were
# never the problem. The copied ones were. Everything else in the letter
# is just that sentence wearing warmer clothes.
# The house in the first line is not a metaphor for wealth; it is the
# boring, load-bearing kind of win that patience buys and hype never
# does. The screenshots line is there because memory edits itself -
# future me will swear he almost sold higher, and only the cold record
# argues back. A letter like this only works if it is specific enough
# to be slightly embarrassing, which is how the writer knows it is his.
LINE = (
    "Dear future me: the coin you almost sold at the bottom paid for this house; "
    "the one you chased at the top paid for this lesson. You never regretted the buys "
    "you understood, only the ones you copied. Keep the keys cold, the screenshots "
    "colder, and never trust a green candle to love you back. - You, poorer and wiser"
)


MAX_CHARS = 500  # the competition gate: entry.txt must be 1..500 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry text violates the gate: must be 1..500 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
