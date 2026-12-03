"""Golden skillet: one pan, ten minutes, about a dollar — leftovers in, breakfast out."""
import os

RECIPE = "The Golden Fridge-Raid Skillet\n\nOne pan, 10 minutes, about $1, ~35 g protein. Crispy-edged oat-and-egg scramble with sweet peas and cool yogurt - the breakfast that eats your leftovers.\n\nServes 1\n\nIngredients\n- 2 eggs\n- 40 g oats\n- 80 g frozen peas\n- 1 slice of bread\n- 100 g Greek yogurt\n- 1 tbsp oil or butter\n- Salt, pepper and chilli flakes\n\nSteps\n1. Heat the oil in a pan over medium-high heat. Add the frozen peas and fry 2 minutes until dry and catching at the edges.\n2. Sprinkle in the oats and a pinch of salt. Stir for 1 minute until they smell toasty.\n3. Beat the eggs with a splash of water, pepper and chilli flakes. Pour into the pan and stir gently until just set, about 2 minutes.\n4. Toast the bread on the pan's dry edge while the eggs set, or in a toaster.\n5. Slide the scramble onto the toast, spoon the yogurt on top and eat it hot.\n\nProtein: ~35 g per serving - eggs 12 g, yogurt 10 g, oats 5 g, bread 4 g, peas 4 g. Washing up: one pan, one fork.\n"

def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    os.chmod(target, 0o644)

if __name__ == "__main__":
    main()
