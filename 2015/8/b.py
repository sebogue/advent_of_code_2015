with open("input.txt", "r") as f:
    lines = f.read().splitlines()
original_len = 0
encoded_len = 0
for line in lines:
    original_len += len(line)
    encoded = '"'
    for c in line:
        if c == '"':
            encoded += '\\"'
        elif c == '\\':
            encoded += '\\\\'
        else:
            encoded += c
    encoded += '"'
    encoded_len += len(encoded)
print(encoded_len - original_len)
