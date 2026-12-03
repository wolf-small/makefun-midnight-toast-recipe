import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Brown-Butter Banana Toast. You need: 1 thick slice of bread, 1 tbsp butter, 1/2 ripe banana, 1 tsp brown sugar, a pinch of cinnamon. Toast the bread until deep golden and crisp. Melt the butter in a small pan over medium heat until it foams, turns amber and smells nutty, about 2 minutes. Lay in the banana, sliced lengthwise, and fry 1 minute per side until caramelized at the edges. Pile the warm banana onto the toast, spoon the brown butter over it, and finish with the sugar and cinnamon. Eat at once, while the centre is still molten and jammy.")
