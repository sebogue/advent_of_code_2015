with open("input.txt", 'r') as f:
    data = f.read()
floor = 0

for idx, char in enumerate(data):
    if(char=='('):
        floor += 1
    else:
        floor -= 1
    if(floor < 0):
        break
print(idx+1) # commence à l'index 1