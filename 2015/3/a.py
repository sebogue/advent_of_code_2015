with open("input.txt", 'r') as f:
    data = f.read()

i = j = 0
s = set()
s.add((0,0))
for char in data:
    if(char == '>'):
        j += 1
    elif(char == '<'):
        j -= 1
    elif(char == '^'):
        i -= 1
    elif(char == 'v'):
        i += 1
    s.add((i,j))

print(len(s))