import itertools

with open("input.txt") as f:
    containers = [int(line.strip()) for line in f]

target = 150
count = 0
for r in range(1, len(containers) + 1):
    for combo in itertools.combinations(containers, r):
        if sum(combo) == target:
            count += 1

print(count)
