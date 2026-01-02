import math

BOSS_HP = 51
BOSS_DAMAGE = 9

SPELLS = {
    "MM":  (53, 0, 4, 0, 0),
    "D":   (73, 2, 2, 0, 0),
    "S":   (113, 0, 0, 6, 0),
    "P":   (173, 0, 0, 0, 6),
    "R":   (229, 0, 0, 0, 0)
}

best = float("inf")

def dfs(p_hp, p_mana, b_hp, shield, poison, recharge, spent, player_turn):
    global best
    if spent >= best:
        return

    # Apply effects
    armor = 7 if shield > 0 else 0
    if poison > 0:
        b_hp -= 3
    if recharge > 0:
        p_mana += 101

    shield = max(0, shield - 1)
    poison = max(0, poison - 1)
    recharge = max(0, recharge - 1)

    if b_hp <= 0:
        best = min(best, spent)
        return

    if player_turn:
        p_hp -= 1
        if p_hp <= 0:
            return

        for k, (cost, heal, dmg, s, p) in SPELLS.items():
            if cost > p_mana:
                continue
            if s and shield > 0:
                continue
            if p and poison > 0:
                continue
            if k == "R" and recharge > 0:
                continue

            dfs(
                p_hp + heal,
                p_mana - cost,
                b_hp - dmg,
                shield + s,
                poison + p,
                recharge + (5 if k == "R" else 0),
                spent + cost,
                False
            )
    else:
        p_hp -= max(1, BOSS_DAMAGE - armor)
        if p_hp > 0:
            dfs(p_hp, p_mana, b_hp, shield, poison, recharge, spent, True)

dfs(50, 500, BOSS_HP, 0, 0, 0, 0, True)
print(best)
