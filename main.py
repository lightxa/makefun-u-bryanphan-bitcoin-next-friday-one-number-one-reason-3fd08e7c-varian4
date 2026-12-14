"""Bitcoin Next Friday: One Number, One Reason.

Writes one sharp line to /output/entry.txt: a single exact USD price
for next Friday and the single concrete mechanism behind it.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin $88,315 next Friday: dealers who sold Friday calls must "
    "sell spot as price slips to stay hedged, turning a small dip "
    "into a self-feeding slide."
)


def write_entry() -> Path:
    """Write the entry to /output/entry.txt, with a local fallback."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
        return primary
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    path = write_entry()
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
