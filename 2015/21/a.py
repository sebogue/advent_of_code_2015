import itertools
import math

# Boss stats
boss_hp = 103
boss_damage = 9
boss_armor = 2

player_hp = 100

# Shop items
weapons = [
    (8, 4, 0),
    (10, 5, 0),
    (25, 6, 0),
    (40, 7, 0),
    (74, 8, 0)
]

armor = [
    (0, 0, 0),      # no armor
    (13, 0, 1),
    (31, 0, 2),
    (53, 0, 3),
    (75, 0, 4),
    (102, 0, 5)
]

rings = [
    (0, 0, 0),      # no ring 1
    (0, 0, 0),      # no ring 2
    (25, 1, 0),
    (50, 2, 0),
    (100, 3, 0),
    (20, 0, 1),
    (40, 0, 2),
    (80, 0, 3)
]

def player_wins(player_damage, player_armor):
    dmg_to_boss = max(1, player_damage - boss_armor)
    dmg_to_player = max(1, boss_damage - player_armor)

    turns_to_kill_boss = math.ceil(boss_hp / dmg_to_boss)
    turns_to_kill_player = math.ceil(player_hp / dmg_to_player)

    return turns_to_kill_boss <= turns_to_kill_player

min_cost = float("inf")

for w in weapons:
    for a in armor:
        for r1, r2 in itertools.combinations(rings, 2):
            cost = w[0] + a[0] + r1[0] + r2[0]
            damage = w[1] + a[1] + r1[1] + r2[1]
            arm = w[2] + a[2] + r1[2] + r2[2]

            if player_wins(damage, arm):
                min_cost = min(min_cost, cost)

print(min_cost)
