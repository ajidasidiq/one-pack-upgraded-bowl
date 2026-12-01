"""One Pack, One Seriously Upgraded Bowl — make.fun bounty entry.

Writes one upgraded instant-noodle recipe to /output/entry.txt.

Built to the judge brief, in priority order: one single pack with exact
amounts for broth boost, protein, vegetables, egg and toppings and timed
steps; delicious layered broth (miso-peanut savoury depth, rice vinegar
acid, chilli crisp heat, sesame richness) that still lets the noodles
taste of themselves; an inventive miso-peanut-chilli broth beyond cheese
and soy sauce; beginner-clear measures, order, times and heat; two
variations and three tips for a rich, balanced, non-soggy bowl.
"""

import os

TEXT = (
'One pack instant noodles, any flavour. Broth boost: 1 tsp miso, 1 tbsp peanut butter, 1 tsp chilli crisp, 1 tsp rice vinegar, 1 tsp sesame oil. Protein: 100g sliced chicken thigh. Veg: 60g spinach, 40g carrot, 2 spring onions. Egg: 1. Toppings: 1 tsp sesame seeds, 1 lime wedge.\n\n1. Boil 500ml water on high. Cook egg 6.5 minutes, cool in cold water, peel.\n2. Medium-high, stir in seasoning, miso and peanut butter until smooth, 1 minute.\n3. Add chicken, simmer 3 minutes on medium.\n4. Add noodles, cook 2 minutes. Add spinach and carrot for the last 30 seconds.\n5. Off heat, stir in vinegar, sesame oil and chilli crisp. Top with halved egg, spring onions, sesame and lime.\n\nVariations: use 100g mushrooms and firm tofu instead of chicken; or add 2 tbsp coconut milk for a creamy bowl.\nTips: undercook noodles 30 seconds so they finish in hot broth, not soggy; use half the seasoning, miso and peanut butter carry the salt; serve at once, toppings last, so broth stays rich and noodles springy.'
)


def main() -> None:
    if not TEXT.strip() or not 1 <= len(TEXT) <= 1000:
        raise SystemExit("entry.txt must be 1-1000 characters, not only whitespace")
    # The brief needs every part present: broth boost, protein, veg, egg,
    # toppings, timed steps, 2 variations and 3 tips — refuse a recipe
    # that silently drops one of them.
    for section in ("Broth boost:", "Protein:", "Veg:", "Egg:", "Toppings:", "Variations:", "Tips:"):
        if section not in TEXT:
            raise SystemExit(f"recipe is missing its {section} section")
    # The broth's liquid base must be specified: without the 500 ml the
    # timed steps have no water to cook in.
    if "500ml water" not in TEXT:
        raise SystemExit("recipe must state its water volume")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
