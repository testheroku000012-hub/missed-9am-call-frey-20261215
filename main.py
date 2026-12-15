"""Missed the 9 AM Call: one-line excuse entry.

Writes the single excuse line to /output/entry.txt for the sealed scorer.
"""

from pathlib import Path

EXCUSE = (
    "Sorry, I got stuck in the elevator at 8:52 with a delivery driver "
    "and forty soup dumplings; we ate two in silence."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120
    assert "\n" not in EXCUSE
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
