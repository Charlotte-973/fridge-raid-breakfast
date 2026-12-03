"""Golden skillet: one pan, ten minutes, about a dollar — last night's leftovers, this morning's breakfast."""
import os

RECIPE = "The Golden Fridge-Raid Skillet\n\nOne pan, ten minutes, about a dollar, roughly 35 g of protein. A crisp oat-and-egg scramble with sweet peas and cool yogurt - the breakfast that turns leftovers into a real meal.\n\nYou need\n- 2 eggs\n- 40 g oats\n- 80 g frozen peas\n- 1 slice of bread\n- 100 g Greek yogurt\n- 1 tbsp oil or butter\n- Salt, pepper and chilli flakes\n\nHow to make it\n1. Warm the oil over a medium-high flame. Fry the peas for two minutes, until the water steams off and the edges crisp.\n2. Scatter in the oats and a pinch of salt. Stir for a minute, until they smell nutty and toasted.\n3. Whisk the eggs with a splash of water, pepper and chilli flakes. Pour in and stir slowly until just set, about two minutes.\n4. Meanwhile toast the bread on a dry corner of the pan, or in a toaster.\n5. Pile the scramble onto the toast, dollop the yogurt on top, and eat it hot.\n\nProtein: about 35 g - eggs 12 g, yogurt 10 g, oats 5 g, bread 4 g, peas 4 g. Washing up: one pan, one fork.\n"

def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    os.chmod(target, 0o644)

if __name__ == "__main__":
    main()
