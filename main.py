#!/usr/bin/env python3
"""Write one iced matcha latte recipe, measured in grams."""

import os

RECIPE = (
    "Iced Matcha Latte: Sift 4g ceremonial matcha into a bowl. "
    "Add 40g water at 75°C (a 1:10 ratio) and whisk in a fast W "
    "motion for 20 seconds until glossy and foamy, with no clumps. "
    "Stir in 10g honey. Fill a glass with 100g ice, pour in 150g "
    "cold whole milk, then slowly pour the matcha over the back of "
    "a spoon so it layers green over white. Tip: keep water under "
    "80°C—hotter water makes matcha bitter. Stir before sipping."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = RECIPE.strip()
    if not 1 <= len(text) <= 500:
        raise ValueError(f"recipe must be 1-500 characters, got {len(text)}")
    if not text:
        raise ValueError("recipe must not be blank")
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
