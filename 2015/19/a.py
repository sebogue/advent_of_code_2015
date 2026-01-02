import re

replacements = []
with open("input.txt") as f:
    lines = [line.strip() for line in f if line.strip()]

for line in lines[:-1]:
    src, dst = line.split(" => ")
    replacements.append((src, dst))

molecule = lines[-1]

distinct_molecules = set()

for src, dst in replacements:
    for match in re.finditer(src, molecule):
        start, end = match.span()
        new_molecule = molecule[:start] + dst + molecule[end:]
        distinct_molecules.add(new_molecule)

print(len(distinct_molecules))
