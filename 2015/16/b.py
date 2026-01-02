import re

mfcsam = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1
}
sues = {}
with open("input.txt") as f:
    for line in f:
        m = re.match(r"Sue (\d+): (.*)", line.strip())
        sue_number = int(m.group(1))
        props = m.group(2).split(", ")
        prop_dict = {}
        for p in props:
            k, v = p.split(": ")
            prop_dict[k] = int(v)
        sues[sue_number] = prop_dict

for number, props in sues.items():
    match = True
    for k, v in props.items():
        if k in ["cats", "trees"]:
            if v <= mfcsam[k]:
                match = False
                break
        elif k in ["pomeranians", "goldfish"]:
            if v >= mfcsam[k]:
                match = False
                break
        else:
            if v != mfcsam[k]:
                match = False
                break
    if match:
        print(number)
        break
