"""Soy Matcha Donuts: 1 kg high-protein flour donut recipe.

Writes the complete recipe to /output/entry.txt (gate: 1-1000 chars UTF-8).
Stdlib only; no network, no secrets.
"""

import os

RECIPE = """SOY MATCHA DONUTS - 1 kg high-protein flour, makes 20

DOUGH: 1 kg high-protein flour, 80 g soy flour, 18 g matcha, 14 g instant yeast, 120 g sugar, 10 g salt, 4 eggs, 360 ml warm soy milk (40C), 90 g melted butter.
1. Mix dry ingredients. Whisk eggs into warm soy milk, add, knead 12 min until elastic. Rest 15 min.
2. Knead in melted butter 6 min until glossy. Cover; proof 75 min at 30C until doubled.
3. Roll 2 cm thick; cut 9 cm rings, 3.5 cm holes. Proof 40 min until puffy.
4. Fry at 180C, 60 sec per side, golden. Drain 3 min on a wire rack.

TOPPINGS: (1) Matcha soy-milk glaze: 120 g icing sugar, 2 tsp matcha, 3 tbsp warm soy milk, whisk smooth. (2) Black-sesame crunch: dip in glaze, sprinkle 40 g toasted black sesame plus 30 g crushed soy nuts.

TIPS: (1) Keep oil 175-185C with a thermometer; cool oil makes greasy donuts. (2) Proof until a dent springs back halfway, never past double. (3) Keep cooled donuts sealed with a bread slice to stay soft overnight."""

def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE.encode('utf-8'))} bytes, {len(RECIPE)} chars)")

if __name__ == "__main__":
    main()
