import re
import random

replacements = []
with open("input.txt") as f:
    lines = [line.strip() for line in f if line.strip()]

for line in lines[:-1]:
    src, dst = line.split(" => ")
    replacements.append((src, dst))

molecule = lines[-1]
inverse_replacements = [(dst, src) for src, dst in replacements]
inverse_replacements.sort(key=lambda x: len(x[0]), reverse=True)
best_steps = None
for _ in range(1000):
    mol = molecule
    steps = 0
    rules = inverse_replacements[:]
    random.shuffle(rules)
    while mol != 'e':
        for dst, src in rules:
            match = re.search(dst, mol)
            if match:
                mol = mol[:match.start()] + src + mol[match.end():]
                steps += 1
                break
        else:
            break
    if mol == 'e':
        if best_steps is None or steps < best_steps:
            best_steps = steps

print(best_steps)
