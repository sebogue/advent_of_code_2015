with open("input.txt", "r") as f:
    lines = f.read().splitlines()
values = {}
deps = {}
for line in lines:
    parts = line.split()
    target = parts[-1]
    if parts[1] == "->" and parts[0].isdigit():
        values[target] = int(parts[0])
    elif parts[0] == "NOT":
        deps[target] = ("NOT", parts[1])
    elif parts[1] == "->":
        deps[target] = ("WIRE", parts[0])
    else:
        deps[target] = (parts[1], parts[0], parts[2])

values['b'] = 3176 # previous value of a in part 1
while True:
    progressed = False
    for wire, expr in deps.items():
        if wire in values:
            continue
        if expr[0] == "WIRE":
            src = expr[1]
            if src in values:
                values[wire] = values[src]
                progressed = True
        elif expr[0] == "NOT":
            src = expr[1]
            if src in values:
                values[wire] = (~values[src]) & 0xFFFF
                progressed = True
        else:
            op, a, b = expr
            av = int(a) if a.isdigit() else values.get(a)
            bv = int(b) if b.isdigit() else values.get(b)
            if av is not None and bv is not None:
                if op == "AND":
                    values[wire] = av & bv
                elif op == "OR":
                    values[wire] = av | bv
                elif op == "LSHIFT":
                    values[wire] = (av << bv) & 0xFFFF
                elif op == "RSHIFT":
                    values[wire] = (av >> bv) & 0xFFFF
                progressed = True
    if not progressed:
        break
print(values["a"])