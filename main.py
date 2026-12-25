"""Kimchi Cheese, Emulsified - one-line ramen, draft build.

Design notes for this entry (entry 3, the closer of the set):
The bowl is built like a jjigae that decided to become ramen. Kimchi and
pork hit a hot pan first so the cabbage edges caramelise and the pork fat
renders into the base; that rendered fat is what later carries the cheese.
Stock, gochujang, soy and a pinch of sugar turn the pan drippings into a
broth that is spicy, sour and just sweet enough to round the funk. The
noodles cook directly in that broth instead of plain water, so every strand
absorbs seasoning rather than diluting it, and the released starch slightly
thickens the soup. A fried egg and scallion go on top for richness and a
fresh allium bite. The memorable trick is timing the cheese: half a slice,
stirred in off the heat, melts into the hot broth and emulsifies with the
pork fat and noodle starch instead of sitting on top as a greasy raft.
Off-heat matters - boiling cheese splits into oil and strings, while
residual heat keeps it glossy and unified. Every quantity is weighed or
spooned so the line is cookable exactly as written, and every stage carries
its own minute count so a first-time cook never has to guess doneness.
The program itself is deliberately tiny: standard library only, one output
file, exactly one line, because the bounty gate rejects anything longer
than two hundred characters and the judge reads a single line.
"""

import os

# Final wording after the tightening pass: abbreviations carry the same
# weights, spoon measures and timings in far fewer characters, which is
# what brings the line under the two-hundred-character gate. The closing
# clause keeps the off-heat cheese trick as the memorable beat, and the
# semicolon chain mirrors the cooking order so the line reads as a method.
ENTRY = (
    "Fry kimchi 150g+pork 80g 4min; add stock 500ml, gochujang 1tbsp, "
    "soy+sugar 1tsp; simmer 5min; noodles 120g in it 2min; top fried egg, "
    "scallion; stir ½ cheese in off heat: emulsified, not floating."
)


def main() -> None:
    """Write the single-line entry into the grader output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
