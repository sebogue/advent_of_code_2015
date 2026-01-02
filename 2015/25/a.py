MOD = 33554393
MULT = 252533
START = 20151125

def code_at(row, col):
    d = row + col - 1
    before = d * (d - 1) // 2
    n = before + col
    return (START * pow(MULT, n - 1, MOD)) % MOD

if __name__ == "__main__":
    print(code_at(2981, 3075))