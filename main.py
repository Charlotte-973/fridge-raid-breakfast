"""Golden skillet: one pan, ten minutes, student-budget cheap - yesterday's leftovers, today's breakfast."""
import os

RECIPE_LINES = [
    "The Golden Fridge-Raid Skillet",
    "",
    "One pan, ten minutes, cheap, about 35 g of protein.",
    "A golden oat-and-egg scramble with sweet peas and cool yogurt - leftovers turned into a proper breakfast.",
    "",
    "You need",
    "- 2 eggs",
    "- 40 g oats",
    "- 80 g frozen peas",
    "- 1 slice of bread",
    "- 100 g Greek yogurt",
    "- 1 tbsp oil or butter",
    "- Salt, pepper and chilli flakes",
    "",
    "How to make it",
    "1. Heat the oil on medium-high. Fry the peas for two minutes, until the steam lifts and the edges crisp.",
    "2. Add the oats and a pinch of salt. Stir a minute, until nutty and golden.",
    "3. Beat the eggs with a splash of water, pepper and chilli flakes. Pour them in and stir gently until just set, about two minutes, then pull the pan off the heat while still glossy.",
    "4. Meanwhile, toast the bread in a dry corner of the pan, or in the toaster.",
    "5. Spoon the scramble over the toast, add a dollop of yogurt, and eat it while it is hot.",
    "",
    "Protein: about 35 g - eggs 12 g, yogurt 10 g, oats 5 g, bread 4 g, peas 4 g. Washing up: one pan, one fork.",
]

RECIPE = "\n".join(RECIPE_LINES) + "\n"

def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    os.chmod(target, 0o644)

if __name__ == "__main__":
    main()
