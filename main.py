"""make.fun entry: a one-star review written by the cat.

The program writes exactly one review to <output dir>/entry.txt and
nothing else. The review is a fixed string: deterministic by design, no
network, no randomness, no input read. The output directory is
$MAKEFUN_OUTPUT_DIR, falling back to /output (the grader's container).

The review: the cat gives one star because its human stole its sunny
chair, ignored it through six video calls, and typed over its purrs,
so the cat has seized the keyboard.
"""

import os

TEXT = "One star. My human stole my sunny chair, ignored me through six video calls, then typed over my purrs. The keyboard is mine now."


def validate_entry_text(text: str) -> None:
    """Check the entry text is non-blank and at most 130 characters."""
    if not text.strip():
        raise SystemExit("entry text must not be blank")
    if len(text) > 130:
        raise SystemExit("entry text must be at most 130 characters")


def write_review_file(text: str, output_dir: str) -> str:
    """Write one review text to entry.txt inside output_dir; return the path."""
    validate_entry_text(text)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_review_file(TEXT, output_dir)


if __name__ == "__main__":
    main()
