from itertools import groupby

num = "1321131112"

for _ in range(50):
    num = "".join(
        str(len(list(group))) + digit
        for digit, group in groupby(num)
    )

print(len(num))