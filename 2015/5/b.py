def pair(s):
    d = {}
    for i in range(0, len(s)-1):
        if(not (s[i],s[i+1]) in d):
            d[(s[i],s[i+1])] = i+1
        else:
            if(i != d.get((s[i],s[i+1]))):
                return True
    return False

def triplet(s):
    for i in range(0, len(s)-2):
        if(s[i]==s[i+2]):
            return True
    return False

total_nice_str = 0
with open("input.txt", 'r') as f:
    data = f.readlines()
for line in data:
    if(pair(line) and triplet(line)):
        total_nice_str += 1
print(total_nice_str)
        
