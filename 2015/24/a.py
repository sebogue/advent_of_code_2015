from itertools import combinations
from math import prod

def quantum_entanglement(weights):
    total = sum(weights)
    assert total % 3 == 0
    target = total // 3

    weights = sorted(weights, reverse=True)

    best_qe = None

    for r in range(1, len(weights)):
        valid_groups = []
        for combo in combinations(weights, r):
            if sum(combo) == target:
                valid_groups.append(combo)

        if not valid_groups:
            continue

        best_qe = min(prod(g) for g in valid_groups)
        break

    return best_qe


if __name__ == "__main__":
    weights = [
        1,3,5,11,13,17,19,23,29,31,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113
    ]
    print(quantum_entanglement(weights))
