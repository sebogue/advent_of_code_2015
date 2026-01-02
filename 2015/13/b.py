import itertools

def parse_input(lines):
    happiness = {}
    people = set()
    for line in lines:
        parts = line.strip().strip(".").split()
        a = parts[0]
        sign = 1 if parts[2] == "gain" else -1
        value = int(parts[3]) * sign
        b = parts[-1]
        happiness[(a, b)] = value
        people.add(a)
        people.add(b)
    return happiness, list(people)

def total_happiness(order, happiness):
    total = 0
    n = len(order)
    for i in range(n):
        left = order[(i - 1) % n]
        right = order[(i + 1) % n]
        person = order[i]
        total += happiness[(person, left)]
        total += happiness[(person, right)]
    return total

def solve(people, happiness):
    first = people[0]
    best = float("-inf")
    for perm in itertools.permutations(people[1:]):
        order = [first] + list(perm)
        best = max(best, total_happiness(order, happiness))
    return best

with open("input.txt", "r") as f:
    lines = f.readlines()
happiness, people = parse_input(lines)
me = "me"
for p in people:
    happiness[(me, p)] = 0
    happiness[(p, me)] = 0
people.append(me)
print(solve(people, happiness))
