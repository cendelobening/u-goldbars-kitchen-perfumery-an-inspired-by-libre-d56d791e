"""Kitchen Perfumery: an inspired-by Libre recipe for one small bottle.

Original home recipe based on Libre's public note families only;
it is inspired-by, not a claim of an exact duplicate.
"""
import os
from pathlib import Path

RECIPE = (
    "Kitchen Perfumery: Inspired-by Libre (not a duplicate)\n"
    "One small 30.0g bottle, about 21% fragrance oils.\n"
    "Top: lavender 0.9g, mandarin 0.7g, blackcurrant 0.4g, petitgrain 0.5g.\n"
    "Heart: lavender 0.8g, orange blossom 0.9g, jasmine 0.6g.\n"
    "Base: musk 0.6g, vanilla 0.5g, cedar 0.3g, ambroxan (ambergris-style) 0.2g.\n"
    "Carrier: perfumer's alcohol 22.6g, distilled water 1.0g.\n"
    "Mix: in clean glass add base, heart, then top to the alcohol; "
    "swirl gently, add water, cap tightly.\n"
    "Macerate: rest dark/cool 14 days, shake daily in week 1; "
    "chill 24h, filter if cloudy, then bottle.\n"
    "Safety: patch-test inner elbow, wait 24h; stop if irritation. "
    "Avoid eyes/broken skin, flame and children.\n"
)


def write_entry() -> Path:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla",
                 "cedar", "ambergris"):
        assert note in RECIPE, note
    output_dir = Path(os.environ.get("OUTPUT_DIR") or "output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    write_entry()
    print(RECIPE, end="")
