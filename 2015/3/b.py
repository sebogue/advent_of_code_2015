with open("input.txt", 'r') as f:
    data = f.read()

i1 = j1 = 0
i2 = j2 = 0
s = set()
s.add((0,0))

for idx, char in enumerate(data):
    if(idx%2==0):
        if(char == '>'):
            j1 += 1
        elif(char == '<'):
            j1 -= 1
        elif(char == '^'):
            i1 -= 1
        elif(char == 'v'):
            i1 += 1
        s.add((i1,j1))
    if(idx%2==1):
        if(char == '>'):
            j2 += 1
        elif(char == '<'):
            j2 -= 1
        elif(char == '^'):
            i2 -= 1
        elif(char == 'v'):
            i2 += 1
        s.add((i2,j2))

print(len(s))