from collections import Counter

# Part 1
waypoints = "roygbv"

with open("input2") as f:
    robot = f.read().strip()

current = 0
total = 0
distance = 0

for char in robot:
    target = waypoints.index(char)

    distance = (target - current) % 6
    if distance == 0: # Repeated characters
        distance = 6
    
    total += distance
    current = target
        
print(total)

# Part 2
current = 0
total = 0
distance = 0

counts = Counter(robot)

reorderedRobot = (
    "r" * counts["r"] +
    "v" * counts["v"] +
    "b" * counts["b"] +
    "g" * counts["g"] +
    "y" * counts["y"] +
    "o" * counts["o"]
)

for char in reorderedRobot:
    target = waypoints.index(char)

    distance = (target - current) % 6
    if distance == 0: # Repeated characters
        distance = 6
    
    total += distance
    current = target
        
print(total)