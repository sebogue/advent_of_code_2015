total = 0
with open("input.txt", 'r') as f:
    data = f.readlines()
for line in data:
    formated_line = line.split('x')
    l = int(formated_line[0])
    w = int(formated_line[1])
    h = int(formated_line[2])
    lwh = [l, w, h]
    lwh.sort()
    total += (l*w*h + 2*lwh[0] + 2*lwh[1])
print(total)
