"""Write an original Libre-inspired DIY perfume recipe to /output/entry.txt.

One 30 g bottle: every ingredient is weighed in grams on a 0.01 g scale.
The fragrance oils/absolutes total 4.95 g; perfumer's alcohol makes up
the remaining 25.05 g. Pure standard library, deterministic output.
"""

import os

ENTRY = """Libre-inspired lavender - original DIY, not the proprietary formula. Bright citrus-lavender over warm vanilla-musk. One 30g bottle; use a 0.01g scale + pipettes.
TOP: lavender oil 0.90g, mandarin oil 0.60g, blackcurrant bud abs. 0.15g, petitgrain oil 0.45g
HEART: lavender abs. 0.60g, orange blossom abs. 0.45g, jasmine abs. 0.30g
BASE: musk accord 0.60g, vanilla abs. 0.45g, cedar oil 0.30g, ambergris accord 0.15g
Perfumer's alcohol 25.05g (total 30.00g).
Mix: weigh base, then heart, then top into a glass spray bottle; add half the alcohol, swirl 1 min, add rest, cap, shake gently.
Macerate 14 days cool/dark, shake 10 sec daily; if sharp, rest 3 more days.
Safety: patch-test 1 spray inside elbow, wait 24h; don't use if itchy/red. Keep from flame/eyes.
"""


def output_path():
    """Prefer /output/entry.txt; fall back locally when it is unwritable."""
    env = os.environ.get("ENTRY_OUTPUT")
    if env:
        return env
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


REQUIRED_NOTES = (
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar", "ambergris",
)


def validate(text):
    """Fail loudly rather than emit an entry the gate/judge would reject."""
    if not 1 <= len(text) <= 800 or not text.strip():
        raise ValueError(f"entry must be 1-800 non-blank chars, got {len(text)}")
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"missing required notes: {', '.join(missing)}")
    for phrase in ("top:", "heart:", "base:", "macerate", "patch-test"):
        if phrase not in lowered:
            raise ValueError(f"missing required section: {phrase}")


def main():
    validate(ENTRY)
    path = output_path()
    try:
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY)
    except OSError:
        if os.environ.get("ENTRY_OUTPUT"):
            raise
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
