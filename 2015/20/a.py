target = 29000000
max_house = target // 10  
presents = [0] * (max_house + 1)

for elf in range(1, max_house + 1):
    for house in range(elf, max_house + 1, elf):
        presents[house] += elf * 10

for house, total in enumerate(presents):
    if total >= target:
        print(house)
        break
