#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams (<=500 chars)."""
import os

TEXT = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 40g water, 10g honey or syrup, 180g cold milk, 120g ice.
1. Sift matcha into a bowl, add water, whisk fast in an M shape 20 seconds until glossy, fine-foamed, lump-free.
2. Stir in sweetener while warm to dissolve.
3. Ice in glass, pour milk, float matcha slowly over a spoon's back for clean layers. Stir once to drink.
Tip: 75C water, never boiling, at 1:10 matcha-to-water; hotter turns matcha bitter and dull."""


def main() -> None:
    assert 1 <= len(TEXT) <= 500, len(TEXT)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(f"wrote {out} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
