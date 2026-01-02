import itertools

with open("input.txt") as f:
    containers = [int(line.strip()) for line in f]

target = 150
all_combos = []
for r in range(1, len(containers) + 1):
    for combo in itertools.combinations(containers, r):
        if sum(combo) == target:
            all_combos.append(combo)

min_len = min(len(c) for c in all_combos)
count_min = sum(1 for c in all_combos if len(c) == min_len)

print(count_min)
