import re

total_time = 2503
with open("input.txt", 'r') as f:
    data = f.read().splitlines()
best_distance = 0
for line in data:
    numbers_str = re.findall(r'\d+', line)
    speed, fly_time, rest_time = map(int, numbers_str)
    
    cycle_time = fly_time + rest_time
    full_cycles = total_time // cycle_time
    remaining_time = total_time % cycle_time
    
    distance = full_cycles * speed * fly_time + speed * min(fly_time, remaining_time)
    best_distance = max(best_distance, distance)
    
print(best_distance)