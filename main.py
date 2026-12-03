"""One-Star Earth: An Alien's Verdict.

Writes a single two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

The review treats Earth's border control as a hotel amenity: a four-hour
arrivals queue ending with an officer declaring the reviewer's home planet
does not exist on their forms, closed with a deadpan verdict a real review
site would publish.

Pure stdlib, deterministic, no network.
"""

import os

REVIEW = (
    "Four hours in the arrivals queue, and the officer informed me "
    "my home planet does not exist on their forms. Would not return."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = REVIEW
    # Gate self-check: 1 to 250 characters, not only whitespace.
    assert 1 <= len(text) <= 250, "review length out of gate range"
    assert text.strip(), "review must not be only whitespace"
    # At most two sentences: count sentence-ending punctuation.
    terminators = sum(1 for ch in text if ch in ".!?")
    assert terminators <= 2, "review must be at most two sentences"
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
