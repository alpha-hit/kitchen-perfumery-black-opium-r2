"""Kitchen Perfumery round-2 entry: inspired-by Black Opium recipe.

Brief: one text, at most 1000 characters; grams per ingredient for a small
batch, simple mixing steps, maceration/curing time, patch-test safety.
Judge weighs accuracy to the public notes first (black coffee, vanilla,
jasmine, orange blossom, pear, pink pepper, patchouli, cedar), then
sensible grams, safe beginner steps, clarity.

Three original candidates drafted in this session:
1. "Last Tram, 11:47 PM" - missed tram, cold pear tart, espresso still
   warm; bottle rested buried in dry rice for steady temperature.
   CHOSEN: specific evening scene, every public note named with grams
   summing to exactly 30.00 g, surprising but plausible rice trick,
   safety (IFRA check, patch test, staining) inside the limit.
2. "Library After Rain" - rejected: generic cosy scene, coffee/vanilla
   buried under paper/rain imagery the judge brief does not reward.
3. "Baker's Apron at Dawn" - rejected: dawn/breakfast framing fights the
   evening coffee-vanilla character and makes pear read as jam.
"""

import os

TITLE = "Last Tram Espresso - 30.00g inspired-by spray"

# (ingredient, grams) - aroma materials first, carrier last.
INGREDIENTS = [
    ("coffee absolute", 1.20),
    ("vanilla absolute", 0.90),
    ("pear accord", 0.60),
    ("jasmine absolute", 0.45),
    ("cedarwood oil", 0.40),
    ("patchouli oil", 0.35),
    ("orange-blossom absolute", 0.30),
    ("dipropylene glycol", 0.20),
    ("pink-pepper oil", 0.10),
    ("perfumer's alcohol", 25.50),
]
BATCH_G = 30.00


def recipe_text():
    aroma = sum(g for _, g in INGREDIENTS[:-1])
    assert abs(sum(g for _, g in INGREDIENTS) - BATCH_G) < 1e-9
    weigh = "; ".join(f"{name} {g:.2f}" for name, g in INGREDIENTS)
    lines = [
        "LAST TRAM 11:47 PM - inspired-by Black Opium, 30.00 g",
        "Missed tram; pear tart cold, espresso warm: coffee-vanilla"
        " glow, jasmine/orange-blossom lift, pear sparkle, pink-pepper"
        " bite, patchouli-cedar dry-down.",
        f"Grams (0.01 g scale): {weigh}. Total 30.00 g"
        f" ({aroma / BATCH_G:.0%} aroma).",
        "Mix: stir absolutes into the glycol in amber glass; add oils,"
        " then alcohol in 3 pours. Cap, roll 1 min, never shake."
        " Rest bottle buried in rice, dark cupboard (steady heat);"
        " macerate 14 days, roll daily week 1. Chill 24 h, filter if"
        " cloudy, cure 7 more days.",
        "Safety: flammable. Patch-test inner elbow 24 h; stop if red/itchy."
        " Avoid eyes, broken skin, children, ingestion; may stain pale"
        " fabric. Check suppliers' IFRA limits, dilute if any is lower."
        " Allergens: vanillin/linalool possible; label date + ingredients.",
    ]
    text = "\n".join(lines)
    assert len(text) <= 1000, len(text)
    return text


def main():
    text = recipe_text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        os.chmod(path, 0o644)
    print(text)


if __name__ == "__main__":
    main()
