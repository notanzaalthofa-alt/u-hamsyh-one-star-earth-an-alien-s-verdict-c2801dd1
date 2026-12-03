"""One-Star Earth: An Alien's Verdict.

Writes a single short text -- a one-star review of planet Earth filed by a
disappointed alien tourist -- to /output/entry.txt.

Pure standard library only (os). Deterministic: the same bytes on every run.
No clock, no model calls, no network, no reads of other files.
"""

import os

REVIEW = (
    "The gravity is far too strong for a tourist planet; "
    "I spent my entire stay clinging to the furniture just to remain upright. "
    "One star, and I will not be re-entering the atmosphere."
)


def validate(text):
    """Check the review against the competition gate before writing it.

    The gate requires UTF-8 text of 1 to 250 characters, not only whitespace,
    and the brief allows at most two sentences.
    """
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 250:
        raise ValueError("review must be 1-250 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("review must not be only whitespace")
    sentences = [s for s in text.split(".") if s.strip()]
    if len(sentences) > 2:
        raise ValueError("review must be at most two sentences")
    if len(encoded) != len(text):
        raise ValueError("review must be plain ASCII/UTF-8 text")
    return text


def main():
    review = validate(REVIEW)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (review + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
