target = 29000000
max_house = target // 11
presents = [0] * (max_house + 1)

for elf in range(1, max_house + 1):
    for i, house in enumerate(range(elf, max_house + 1, elf)):
        presents[house] += elf * 11
        if i == 49:
            break

for house, total in enumerate(presents):
    if total >= target:
        print(house)
        break
