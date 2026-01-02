import itertools

with open("input.txt", "r") as f:
    lines = f.read().splitlines()

dist = {}
cities = set()
for line in lines:
    a, _, b, _, d = line.split()
    d = int(d)
    cities.update([a, b])
    dist[(a, b)] = d
    dist[(b, a)] = d
def path_length(path):
    total = 0
    for i in range(len(path) - 1):
        total += dist[(path[i], path[i + 1])]
    return total
best = float("inf")
for perm in itertools.permutations(cities): # since small amount of cities it's acceptable
    best = min(best, path_length(perm))
print(best)