def increment(password: str) -> str:
    pw = list(password)
    i = len(pw) - 1
    while i >= 0:
        pw[i] = chr(ord(pw[i]) + 1)
        if pw[i] > 'z':
            pw[i] = 'a'
            i -= 1
            continue
        if pw[i] in ('i', 'o', 'l'):
            pw[i] = chr(ord(pw[i]) + 1)
            for j in range(i + 1, len(pw)):
                pw[j] = 'a'
        break
    return ''.join(pw)

def has_straight(password: str) -> bool:
    for i in range(len(password) - 2):
        a, b, c = password[i:i+3]
        if ord(b) == ord(a) + 1 and ord(c) == ord(b) + 1:
            return True
    return False

def has_two_pairs(password: str) -> bool:
    pairs = set()
    i = 0
    while i < len(password) - 1:
        if password[i] == password[i+1]:
            pairs.add(password[i])
            i += 2
        else:
            i += 1
    return len(pairs) >= 2

def is_valid(password: str) -> bool:
    if any(c in password for c in ('i', 'o', 'l')):
        return False
    return has_straight(password) and has_two_pairs(password)

def next_password(password: str) -> str:
    while True:
        password = increment(password)
        if is_valid(password):
            return password

start = "vzbxxyzz"
result = next_password(start)
print(result)
