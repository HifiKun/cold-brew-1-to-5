"""Write one 180-character cold brew concentrate recipe to /output/entry.txt.

Design notes (why these numbers):
- 100g coffee to 500g water is a true 1:5 concentrate: strong enough to
  dilute, weak enough to extract evenly in a home jar.
- Coarse, breadcrumb-sized grounds keep fines (and their bitterness) out
  of the cup; cold filtered water avoids chlorine flavours.
- 16 hours at about 20C is the sweet spot: shorter tastes sour and thin,
  much longer turns woody and bitter.
- Paper straining without squeezing the grounds is the pro secret:
  pressing the cake forces bitter fines and oils through the filter.
- Diluting 1 part concentrate to 2 parts water/ice lands near a normal
  drinking strength (roughly 1:15 overall) without tasting watery.
"""

import os

RECIPE = (
    "100g coarse breadcrumb-ground coffee + 500g cold filtered water (1:5) "
    "in jar; stir 10s, steep 16h at 20C. Paper-strain, never squeeze "
    "grounds (bitterness). Dilute 1:2 in water/ice."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    except OSError:
        # Local runs without a writable /output still produce the entry.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    print(f"wrote {len(RECIPE)} chars to {path}")


if __name__ == "__main__":
    main()
