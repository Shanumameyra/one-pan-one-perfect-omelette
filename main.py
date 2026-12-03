#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun entry.

Writes one complete omelette recipe as plain text to /output/entry.txt.
Gate: UTF-8 text, 1 to 1000 characters, not only whitespace.
Deterministic: the same bytes on every run, no input, no randomness.
"""

import os

ENTRY = """THE GOLDEN 3-EGG OMELETTE

You need: 3 large eggs, 1 tbsp cold butter, 2 tbsp grated Gruyere, 1 tbsp chopped chives, 1/4 tsp salt, a pinch of pepper, 1 tbsp water.

1. Beat the eggs with the salt, pepper and water for 20 seconds -- streaky, not frothy.
2. Heat a 20 cm pan over medium-high for 30 seconds. Add the butter; when it foams (about 20 seconds), swirl to coat.
3. Pour in the eggs. Stir gently for 20 seconds, then stop and let the base set for 30 seconds.
4. Scatter cheese and chives over one half, fold, slide onto a plate. Rest 30 seconds -- the centre stays soft.

VARIATIONS: (1) Mushroom & thyme -- saute 4 sliced mushrooms in the butter first, 2 minutes. (2) Smoked salmon & dill -- fold in 30 g salmon and 1 tsp dill instead of the cheese.

TIPS: (1) Cold butter + water makes steam, and steam keeps it fluffy. (2) Take it off the heat while the top still looks wet -- it finishes on the plate, never rubbery. (3) Salt before beating, never after, for tender golden curds.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    assert text.strip(), "entry is only whitespace"
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        fallback = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print(f"wrote fallback {fallback} ({len(text)} chars)")
        return
    print(f"wrote {out} ({len(text)} chars)")


if __name__ == "__main__":
    main()
