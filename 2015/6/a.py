import re

lights = [[0 for _ in range(1000)] for _ in range(1000)]
def turnOff(x_start, x_end, y_start, y_end):
    for i in range(x_start, x_end+1):
        for j in range(y_start, y_end+1):
            lights[i][j] = 0
def turnOn(x_start, x_end, y_start, y_end):
    for i in range(x_start, x_end+1):
        for j in range(y_start, y_end+1):
            lights[i][j] = 1
def toggle(x_start, x_end, y_start, y_end):
    for i in range(x_start, x_end+1):
        for j in range(y_start, y_end+1):
            lights[i][j] = 0 if lights[i][j]==1 else 1

with open("input.txt", 'r') as f:
    data = f.readlines()

pattern = r"(\d+),(\d+)"
for line in data:
    matches = re.findall(pattern, line)
    int_pairs = [(int(a), int(b)) for a, b in matches]
    a = int_pairs[0]
    b = int_pairs[1]
    x_start = min(a[0], b[0])
    x_end = max(a[0], b[0])
    y_start = min(a[1], b[1])
    y_end = max(a[1], b[1])
    if('off' in line):
        turnOff(x_start, x_end, y_start, y_end)
    elif('on' in line):
        turnOn(x_start, x_end, y_start, y_end)
    elif('toggle' in line):
        toggle(x_start, x_end, y_start, y_end)
total = 0
for i in range(0, len(lights)):
    for j in range(0, len(lights[i])):
        if(lights[i][j]==1):
            total += 1
print(total)