import re

ingredients = []
with open("input.txt", "r") as f:
    for line in f:
        name, rest = line.strip().split(": ")
        props = list(map(int, re.findall(r"-?\d+", rest)))
        ingredients.append({
            "name": name,
            "capacity": props[0],
            "durability": props[1],
            "flavor": props[2],
            "texture": props[3],
            "calories": props[4]
        })

n = len(ingredients)
best_score = 0
def generate_combinations(total, n):
    if n == 1:
        yield [total]
    else:
        for i in range(total + 1):
            for rest in generate_combinations(total - i, n - 1):
                yield [i] + rest

for amounts in generate_combinations(100, n):
    totals = {"capacity": 0, "durability": 0, "flavor": 0, "texture": 0, "calories": 0}
    for amt, ing in zip(amounts, ingredients):
        totals["capacity"] += amt * ing["capacity"]
        totals["durability"] += amt * ing["durability"]
        totals["flavor"] += amt * ing["flavor"]
        totals["texture"] += amt * ing["texture"]
        totals["calories"] += amt * ing["calories"]
    if totals["calories"] != 500:
        continue  
    for key in ["capacity", "durability", "flavor", "texture"]:
        totals[key] = max(0, totals[key])
    score = totals["capacity"] * totals["durability"] * totals["flavor"] * totals["texture"]
    best_score = max(best_score, score)
print(best_score)
