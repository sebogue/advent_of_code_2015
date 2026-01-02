with open("input.txt", "r") as f:
    lines = f.read().splitlines()

code_len = 0
mem_len = 0

for line in lines:
    code_len += len(line)
    value = eval(line)
    mem_len += len(value)

print(code_len - mem_len)
