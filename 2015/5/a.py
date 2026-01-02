def countVowel(s):
    count_vowel = 0
    for char in s:
        if(char=='a' or char=='e' or char=='i' or char=='o' or char=='u'):
            count_vowel += 1
        if(count_vowel >= 3):
            return True
    return False
def twiceInARow(s):
    prev = None
    for char in s:
        if(char == prev):
            return True
        prev = char
    return False

def containsIllegal(s):
    illegals = ['ab', 'cd', 'pq', 'xy']
    for illegal in illegals:
        if(illegal in s):
            return True
    return False

total_nice_str = 0
with open("input.txt", 'r') as f:
    data = f.readlines()
for line in data:
    vowel = countVowel(line)
    twice = twiceInARow(line)
    illegal = containsIllegal(line)
    if(vowel and twice and not illegal):
        total_nice_str += 1
print(total_nice_str)
        
