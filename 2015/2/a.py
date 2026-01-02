total = 0
with open("input.txt", 'r') as f:
    data = f.readlines()
for line in data:
    formated_line = line.split('x')
    l = int(formated_line[0])
    w = int(formated_line[1])
    h = int(formated_line[2])
    total += (2*l*w + 2*w*h + 2*h*l + min(l*w, w*h, h*l))
print(total)
