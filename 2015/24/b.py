from itertools import combinations
from math import prod

def quantum_entanglement_4_groups(weights):
    total = sum(weights)
    assert total % 4 == 0
    target = total // 4
    weights = sorted(weights, reverse=True)
    for r in range(1, len(weights)):
        candidates = []
        for combo in combinations(weights, r):
            if sum(combo) == target:
                candidates.append(combo)
        if not candidates:
            continue
        return min(prod(c) for c in candidates)


if __name__ == "__main__":
    weights = [
        1,3,5,11,13,17,19,23,29,31,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113
    ]
    print(quantum_entanglement_4_groups(weights))
