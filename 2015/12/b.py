import json

def sum_numbers(obj):
    if isinstance(obj, int):
        return obj
    elif isinstance(obj, list):
        return sum(sum_numbers(x) for x in obj)
    elif isinstance(obj, dict):
        if "red" in obj.values():
            return 0
        return sum(sum_numbers(v) for v in obj.values())
    else:
        return 0
with open("input.txt", "r") as f:
    data = json.load(f)
result = sum_numbers(data)
print(result)