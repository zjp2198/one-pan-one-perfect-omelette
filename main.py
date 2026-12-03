#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes one complete omelette recipe - exact amounts, step by step
cooking with times and heat, two variations and three tips - to
/output/entry.txt.
"""

import os

RECIPE = """BROWN-BUTTER CHIVE & GRUYÈRE OMELETTE

You need: 3 large eggs, 1 tbsp cold water, 1/8 tsp salt, a pinch of pepper, 1 tbsp butter, 2 tbsp grated Gruyère, 1 tbsp snipped chives.

1. Whisk eggs, water, salt and pepper 20 seconds until frothy.
2. Melt butter in a 20 cm nonstick pan over medium-low heat, 45 seconds, until foaming, golden and nutty.
3. Pour in eggs; stir slowly 20 seconds, then leave it 30 seconds until the edges set and the top stays glossy.
4. Scatter Gruyère and chives on one half, fold, slide onto a warm plate and rest 30 seconds — golden outside, creamy inside, never rubbery.

VARIATIONS: (1) Miso mushroom — sauté 3 sliced mushrooms for 2 minutes; stir 1 tsp white miso into the eggs. (2) Kimchi & cheddar — swap Gruyère for 2 tbsp cheddar and 2 tbsp chopped kimchi, plus sesame seeds.

TIPS: (1) Cold water, not milk, keeps eggs fluffy. (2) Pull off heat while the top still shines. (3) Medium-low, never high: a hot pan browns the eggs, and browned eggs turn rubbery."""

def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-1000 characters,
    # not only white space. Fail loudly instead of shipping a bad entry.
    text = RECIPE.strip()
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise SystemExit(f"recipe fails the gate: {len(text)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify: the grader reads these exact bytes.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != text:
        raise SystemExit("entry.txt round-trip mismatch")

if __name__ == "__main__":
    main()
