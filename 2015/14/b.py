import re

total_time = 2503
with open("input.txt", 'r') as f:
    data = f.read().splitlines()

reindeer = []
for line in data:
    numbers_str = re.findall(r'\d+', line)
    speed, fly_time, rest_time = map(int, numbers_str)
    reindeer.append({
        "speed": speed,
        "fly_time": fly_time,
        "rest_time": rest_time,
        "distance": 0,
        "points": 0,
        "time_in_cycle": 0,
        "flying": True
    })

for t in range(1, total_time + 1):
    for r in reindeer:
        if r["flying"]:
            r["distance"] += r["speed"]
        r["time_in_cycle"] += 1
        if r["flying"] and r["time_in_cycle"] == r["fly_time"]:
            r["flying"] = False
            r["time_in_cycle"] = 0
        elif not r["flying"] and r["time_in_cycle"] == r["rest_time"]:
            r["flying"] = True
            r["time_in_cycle"] = 0

    max_distance = max(r["distance"] for r in reindeer)
    for r in reindeer:
        if r["distance"] == max_distance:
            r["points"] += 1

winning_points = max(r["points"] for r in reindeer)
print(winning_points)
